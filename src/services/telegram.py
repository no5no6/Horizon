"""Telegram Bot API HTML message builder with collapsible detail blocks."""

from __future__ import annotations

import html
import os
import re
from typing import Any, Optional

from ..ai.localization import get_labels, normalize_language
from ..ai.summarizer import DailySummarizer, _code_span, _pangu, _safe_url, _xml_text
from ..models import ContentItem
from . import wecom

# Telegram sendMessage text limit is 4096 UTF-16 code units after entity parsing.
# Keep a safe margin so tags, emojis, and ellipsis never push over the wire limit.
TELEGRAM_UTF16_LIMIT = 4096
_SAFE_UTF16_BUDGET = 3950
TELEGRAM_CHAT_ID_ENV = "TELEGRAM_CHAT_ID"

_HTML_TAG_RE = re.compile(r"<[^>]+>")
_UNRESOLVED_ENV_RE = re.compile(r"^\$\{[A-Za-z_][A-Za-z0-9_]*\}$")


def _utf16_len(text: str) -> int:
    """Count UTF-16 code units as measured by Telegram Bot API."""
    return len(text.encode("utf-16-le")) // 2


def visible_utf16_len(html_text: str) -> int:
    """Measure Telegram-parsed visible text length after stripping HTML tags."""
    plain = html.unescape(_HTML_TAG_RE.sub("", html_text))
    return _utf16_len(plain)


def _truncate_plain_utf16(text: str, max_units: int) -> str:
    """Truncate plain text to at most max_units UTF-16 code units."""
    if max_units <= 0:
        return ""
    if _utf16_len(text) <= max_units:
        return text
    suffix = "…"
    budget = max(0, max_units - _utf16_len(suffix))
    acc: list[str] = []
    used = 0
    for ch in text:
        ch_units = 2 if ord(ch) > 0xFFFF else 1
        if used + ch_units > budget:
            break
        acc.append(ch)
        used += ch_units
    return "".join(acc).rstrip() + suffix


def _escape_html(value: object, language: str = "en") -> str:
    """Escape plain text for Telegram HTML mode with optional CJK Pangu spacing."""
    cleaned = _xml_text(value).strip()
    if language == "zh":
        cleaned = _pangu(cleaned)
    return html.escape(cleaned, quote=False)


def _resolve_request_options(request_body: Any) -> dict[str, Any]:
    """Extract Telegram sendMessage fields (chat_id, thread, flags) from config or env."""
    opts: dict[str, Any] = {}
    if isinstance(request_body, dict):
        for key in ("chat_id", "message_thread_id", "disable_notification", "protect_content"):
            val = request_body.get(key)
            if val is not None and val != "":
                if isinstance(val, str) and _UNRESOLVED_ENV_RE.match(val.strip()):
                    continue
                opts[key] = val
    if "chat_id" not in opts:
        env_chat_id = os.getenv(TELEGRAM_CHAT_ID_ENV, "").strip()
        if env_chat_id:
            opts["chat_id"] = env_chat_id
    return opts


def build_payload(html_text: str, request_body: Any = None) -> dict[str, Any]:
    """Wrap rendered HTML text into a Telegram Bot API sendMessage JSON payload."""
    payload = _resolve_request_options(request_body)
    payload["text"] = html_text
    payload["parse_mode"] = "HTML"
    payload["link_preview_options"] = {"is_disabled": True}
    return payload


def _format_source_line(item: ContentItem, labels: dict[str, str], language: str) -> str:
    """Render compact source, author, timestamp, and discussion link metadata."""
    meta = item.metadata
    parts = [_escape_html(item.source_type.value)]
    if meta.get("subreddit"):
        parts.append(_escape_html(f"r/{meta['subreddit']}", language))
    name = meta.get("feed_name") or item.author or "unknown"
    parts.append(_escape_html(name, language))
    if item.published_at:
        parts.append(_escape_html(labels["published_at"].format(dt=item.published_at)))
    line = f"<i>📡 {' · '.join(parts)}</i>"

    discussion_url = meta.get("discussion_url")
    if discussion_url and str(discussion_url) != str(item.url):
        safe_disc = _safe_url(discussion_url)
        if safe_disc:
            disc_label = _escape_html(labels["discussion"])
            line += f' · <a href="{safe_disc}">{disc_label}</a>'
    return line


def _format_tags_line(item: ContentItem, language: str) -> str:
    """Render analysis tags as monospace pills."""
    analysis = item.processing.analysis if item.processing else None
    tags = [tag for tag in map(_code_span, analysis.tags) if tag] if analysis else []
    if not tags:
        return ""
    pills = "  ".join(f"<code>#{html.escape(tag, quote=False)}</code>" for tag in tags[:6])
    return f"🏷 {pills}"


def _extract_lead_and_details(
    item: ContentItem,
    labels: dict[str, str],
    language: str,
) -> tuple[str, list[tuple[str, str]], list[tuple[str, Optional[str]]]]:
    """Split item blocks into an always-visible lead paragraph and collapsible detail sections."""
    artifact = item.processing.artifacts.get(language) if item.processing else None
    analysis = item.processing.analysis if item.processing else None

    lead_text = ""
    detail_sections: list[tuple[str, str]] = []

    if artifact and artifact.blocks:
        primary = next((b for b in artifact.blocks if b.primary), None)
        if primary is not None:
            lead_text = primary.content
            secondary_blocks = [b for b in artifact.blocks if not b.primary]
        else:
            # Profiles like tech-blog have no primary block; show the first block up front
            # (prefixed with its title) and fold remaining blocks into the expandable quote.
            first = artifact.blocks[0]
            lead_text = f"【{first.title}】{first.content}"
            secondary_blocks = list(artifact.blocks[1:])

        for block in secondary_blocks:
            if block.content and block.content.strip():
                detail_sections.append((block.title, block.content))
    elif analysis and analysis.summary:
        lead_text = analysis.summary

    references: list[tuple[str, Optional[str]]] = []
    seen_urls: set[str] = set()
    for src in (artifact.sources if artifact else []):
        ref_url = _safe_url(src.url)
        if ref_url and ref_url in seen_urls:
            continue
        if ref_url:
            seen_urls.add(ref_url)
        references.append((src.title or ref_url or labels["references"], ref_url))

    return lead_text, detail_sections, references


def _resolve_item_group_name(
    item: ContentItem,
    fallback_profile_name: str,
    category_labels: Optional[dict[str, str]],
) -> str:
    """Prefer the user's configured interest-group name over the generic profile title."""
    if category_labels:
        cat = str(item.metadata.get("category") or "").strip()
        if cat and cat in category_labels:
            return category_labels[cat]
    return fallback_profile_name


def _group_entries_for_telegram(
    important_items: list[ContentItem],
    language: str,
    summarizer: DailySummarizer,
    category_labels: Optional[dict[str, str]],
    category_order: Optional[list[str]] = None,
) -> list[tuple[str, list[tuple[ContentItem, str, float | str, str]]]]:
    """Group items by configured interest domain when available, else by profile."""
    view = summarizer.build_view(important_items, language)
    if not category_labels:
        return [
            (
                group.name,
                [(vi.item, vi.title, vi.score, group.name) for vi in group.items],
            )
            for group in view.groups
        ]

    buckets: dict[str, list[tuple[ContentItem, str, float | str, str]]] = {}
    for group in view.groups:
        for vi in group.items:
            gname = _resolve_item_group_name(vi.item, group.name, category_labels)
            buckets.setdefault(gname, []).append((vi.item, vi.title, vi.score, group.name))

    ordered_names: list[str] = []
    for name in (category_order or []):
        if name in buckets and name not in ordered_names:
            ordered_names.append(name)
    for name in buckets:
        if name not in ordered_names:
            ordered_names.append(name)

    return [(name, buckets[name]) for name in ordered_names]


def render_item_html(
    item: ContentItem,
    *,
    profile_name: str,
    group_name: Optional[str] = None,
    index: int,
    group_total: int,
    title: str,
    score: float | str,
    language: str = "zh",
) -> str:
    """Render one selected item as a magazine-style Telegram HTML message."""
    labels = get_labels(language)
    display_group = group_name or profile_name
    score_badge = f" ⭐️ <b>{html.escape(str(score))}/10</b>" if score != "?" and score != "" else ""
    profile_tag = (
        f" · <i>{_escape_html(profile_name, language)}</i>"
        if group_name and group_name != profile_name
        else ""
    )
    header = f"<b>【{_escape_html(display_group, language)} {index}/{group_total}】</b>{profile_tag}{score_badge}"

    escaped_title = _escape_html(title, language)
    safe_item_url = _safe_url(item.url)
    title_line = (
        f'<a href="{safe_item_url}"><b>{escaped_title}</b></a>'
        if safe_item_url
        else f"<b>{escaped_title}</b>"
    )

    source_line = _format_source_line(item, labels, language)
    tags_line = _format_tags_line(item, language)
    lead_raw, detail_sections, references = _extract_lead_and_details(item, labels, language)

    fixed_parts = [header, title_line, source_line]
    if tags_line:
        fixed_parts.append(tags_line)
    fixed_cost = sum(visible_utf16_len(p) for p in fixed_parts) + 16

    lead_budget = max(300, min(1400, _SAFE_UTF16_BUDGET - fixed_cost))
    lead_plain = _truncate_plain_utf16(
        _pangu(_xml_text(lead_raw).strip()) if language == "zh" else _xml_text(lead_raw).strip(),
        lead_budget,
    )
    lead_html = html.escape(lead_plain, quote=False)

    used_cost = fixed_cost + _utf16_len(lead_plain)
    detail_budget = max(0, _SAFE_UTF16_BUDGET - used_cost)

    expandable_chunks: list[str] = []
    remaining = detail_budget
    for sec_title, sec_body in detail_sections:
        title_clean = _pangu(_xml_text(sec_title).strip()) if language == "zh" else _xml_text(sec_title).strip()
        heading = f"「{title_clean}」\n"
        if remaining <= _utf16_len(heading) + 20:
            break
        body_clean = _pangu(_xml_text(sec_body).strip()) if language == "zh" else _xml_text(sec_body).strip()
        body_trimmed = _truncate_plain_utf16(body_clean, remaining - _utf16_len(heading) - 4)
        expandable_chunks.append(
            f"<b>{html.escape(f'「{title_clean}」', quote=False)}</b>\n{html.escape(body_trimmed, quote=False)}"
        )
        remaining -= _utf16_len(heading) + _utf16_len(body_trimmed) + 2

    if references and remaining > 40:
        ref_heading = _xml_text(labels["references"]).strip()
        ref_lines: list[str] = []
        used_refs = _utf16_len(ref_heading) + 2
        for ref_title, ref_url in references[:5]:
            clean_ref = _truncate_plain_utf16(_xml_text(ref_title).strip(), 80)
            line_cost = _utf16_len(clean_ref) + 4
            if used_refs + line_cost > remaining:
                break
            escaped_ref = html.escape(clean_ref, quote=False)
            if ref_url:
                ref_lines.append(f'• <a href="{ref_url}">{escaped_ref}</a>')
            else:
                ref_lines.append(f"• {escaped_ref}")
            used_refs += line_cost
        if ref_lines:
            expandable_chunks.append(
                f"<b>{html.escape(ref_heading, quote=False)}</b>\n" + "\n".join(ref_lines)
            )

    blocks = [f"{header}\n{title_line}"]
    if lead_html:
        blocks.append(lead_html)
    blocks.append(source_line)
    if expandable_chunks:
        inner = "\n\n".join(expandable_chunks)
        blocks.append(f"<blockquote expandable>{inner}</blockquote>")
    if tags_line:
        blocks.append(tags_line)

    return normalize_language("\n\n".join(blocks), language)


# Telegram caps formatting entities at 100 per message; reserve headroom for headings.
_MAX_LINKS_PER_OVERVIEW_CARD = 80


def render_overview_pages_html(
    important_items: list[ContentItem],
    all_items_count: int,
    date_label: str,
    language: str,
    summarizer: DailySummarizer,
    published_url: Optional[str] = None,
    category_labels: Optional[dict[str, str]] = None,
    category_order: Optional[list[str]] = None,
) -> list[str]:
    """Render all selected items into one or more compact grouped list cards without dropping rows."""
    labels = get_labels(language)
    header_title = _escape_html(f"{labels['header']} · {date_label}", language)

    if not important_items:
        empty_note = _escape_html(labels["collapsible_empty"].format(total=all_items_count), language)
        return [normalize_language(f"🌅 <b>{header_title}</b>\n\n<blockquote>{empty_note}</blockquote>", language)]

    selected_note = _escape_html(
        labels["overview_selected"].format(selected=len(important_items), total=all_items_count),
        language,
    )
    quote_lines = [selected_note]
    if published_url:
        safe_pub = html.escape(published_url, quote=True)
        read_label = _escape_html(labels["card_read_text"], language)
        quote_lines.append(f'🌐 <a href="{safe_pub}">{read_label}</a>')

    first_header_sections = [
        f"🌅 <b>{header_title}</b>",
        "<blockquote>" + "\n".join(quote_lines) + "</blockquote>",
    ]

    grouped = _group_entries_for_telegram(
        important_items, language, summarizer, category_labels, category_order
    )

    pages_sections: list[list[str]] = [list(first_header_sections)]
    used_units = sum(visible_utf16_len(s) for s in first_header_sections) + 10
    used_links = 1 if published_url else 0

    def start_next_page() -> None:
        nonlocal used_units, used_links
        cont_title = f"🌅 <b>{header_title}（续）</b>"
        pages_sections.append([cont_title])
        used_units = visible_utf16_len(cont_title) + 10
        used_links = 0

    for group_title, entries in grouped:
        escaped_group = _escape_html(group_title, language)
        prefix = "" if (group_title and ord(group_title[0]) > 0x2000 and not ("\u4e00" <= group_title[0] <= "\u9fff")) else "📂 "
        base_heading = f"<b>{prefix}{escaped_group}</b>"
        heading_cost = visible_utf16_len(base_heading) + 2

        current_lines: list[str] = []
        for idx, (entry_item, entry_title, entry_score, _) in enumerate(entries, start=1):
            title_plain = _truncate_plain_utf16(_xml_text(entry_title).strip(), 90)
            score_suffix = f" ⭐️ {entry_score}" if entry_score != "?" else ""
            row_cost = _utf16_len(f"{idx}. {title_plain}{score_suffix}") + 2
            extra_heading = heading_cost if not current_lines else 0

            if (used_units + extra_heading + row_cost > _SAFE_UTF16_BUDGET - 20) or (
                used_links + 1 > _MAX_LINKS_PER_OVERVIEW_CARD
            ):
                if current_lines:
                    pages_sections[-1].append("\n".join(current_lines))
                    current_lines = []
                start_next_page()
                cont_suffix = "（续）" if idx > 1 else ""
                current_lines = [f"<b>{prefix}{escaped_group}{cont_suffix}</b>"]
                used_units += heading_cost + 4
            elif not current_lines:
                current_lines = [base_heading]
                used_units += heading_cost

            escaped_t = _escape_html(title_plain, language)
            safe_u = _safe_url(entry_item.url)
            link_part = f'<a href="{safe_u}">{escaped_t}</a>' if safe_u else escaped_t
            current_lines.append(f"{idx}. {link_part}{html.escape(score_suffix, quote=False)}")
            used_units += row_cost
            if safe_u:
                used_links += 1

        if current_lines:
            pages_sections[-1].append("\n".join(current_lines))

    return [normalize_language("\n\n".join(sec), language) for sec in pages_sections]


def render_overview_html(
    important_items: list[ContentItem],
    all_items_count: int,
    date_label: str,
    language: str,
    summarizer: DailySummarizer,
    published_url: Optional[str] = None,
    category_labels: Optional[dict[str, str]] = None,
    category_order: Optional[list[str]] = None,
) -> str:
    """Render the digest overview card with clickable headlines and optional web link."""
    labels = get_labels(language)
    header_title = _escape_html(f"{labels['header']} · {date_label}", language)

    if not important_items:
        empty_note = _escape_html(labels["collapsible_empty"].format(total=all_items_count), language)
        text = f"🌅 <b>{header_title}</b>\n\n<blockquote>{empty_note}</blockquote>"
        return normalize_language(text, language)

    selected_note = _escape_html(
        labels["overview_selected"].format(selected=len(important_items), total=all_items_count),
        language,
    )
    quote_lines = [selected_note]
    if published_url:
        safe_pub = html.escape(published_url, quote=True)
        read_label = _escape_html(labels["card_read_text"], language)
        quote_lines.append(f'🌐 <a href="{safe_pub}">{read_label}</a>')

    sections = [
        f"🌅 <b>{header_title}</b>",
        "<blockquote>" + "\n".join(quote_lines) + "</blockquote>",
    ]

    used = sum(visible_utf16_len(s) for s in sections) + 10
    grouped = _group_entries_for_telegram(
        important_items, language, summarizer, category_labels, category_order
    )
    truncated = False

    for group_title, entries in grouped:
        escaped_group = _escape_html(group_title, language)
        prefix = "" if (group_title and ord(group_title[0]) > 0x2000 and not ("\u4e00" <= group_title[0] <= "\u9fff")) else "📂 "
        group_heading = f"<b>{prefix}{escaped_group}</b>"
        lines = [group_heading]
        used += visible_utf16_len(group_heading) + 2

        for idx, (entry_item, entry_title, entry_score, _) in enumerate(entries, start=1):
            title_plain = _truncate_plain_utf16(_xml_text(entry_title).strip(), 90)
            score_suffix = f" ⭐️ {entry_score}" if entry_score != "?" else ""
            row_cost = _utf16_len(f"{idx}. {title_plain}{score_suffix}") + 2
            if used + row_cost > _SAFE_UTF16_BUDGET - 60:
                truncated = True
                break
            escaped_t = _escape_html(title_plain, language)
            safe_u = _safe_url(entry_item.url)
            link_part = f'<a href="{safe_u}">{escaped_t}</a>' if safe_u else escaped_t
            lines.append(f"{idx}. {link_part}{html.escape(score_suffix, quote=False)}")
            used += row_cost

        if len(lines) > 1:
            sections.append("\n".join(lines))
        if truncated:
            break

    if truncated:
        more = "…" if language != "zh" else "……（更多条目见上方单条推送或网页版）"
        sections.append(f"<i>{html.escape(more, quote=False)}</i>")

    return normalize_language("\n\n".join(sections), language)


def render_plain_alert_html(title: str, body: str) -> str:
    """Format failure or manual webhook notifications safely for Telegram HTML mode."""
    safe_title = html.escape(_truncate_plain_utf16(_xml_text(title).strip(), 200), quote=False)
    budget = _SAFE_UTF16_BUDGET - _utf16_len(title) - 20
    safe_body = html.escape(_truncate_plain_utf16(_xml_text(body).strip(), budget), quote=False)
    if not safe_body:
        return f"<b>{safe_title}</b>"
    return f"⚠️ <b>{safe_title}</b>\n\n<pre>{safe_body}</pre>"


def build_telegram_messages(
    *,
    base_vars: dict[str, Any],
    important_items: list[ContentItem],
    all_items_count: int,
    date: str,
    lang: str,
    summarizer: DailySummarizer,
    delivery: str,
    overview_position: str,
    published_template: Optional[str],
    request_body: Any,
    category_labels: Optional[dict[str, str]] = None,
    category_order: Optional[list[str]] = None,
) -> list[dict[str, Any]]:
    """Build all Telegram webhook message dicts for one language run."""
    labels = get_labels(lang)
    date_display = str(base_vars.get("date_display") or date)
    published_url = wecom.published_digest_url(published_template, base_vars)

    if delivery == "summary" or not important_items:
        kind = "summary" if delivery == "summary" else "overview"
        title_key = "title_daily" if kind == "summary" else "title_overview"
        overview_pages = render_overview_pages_html(
            important_items=important_items,
            all_items_count=all_items_count,
            date_label=date_display,
            language=lang,
            summarizer=summarizer,
            published_url=published_url,
            category_labels=category_labels,
            category_order=category_order,
        )
        total_pages = len(overview_pages)
        return [
            {
                **base_vars,
                "message_title": (
                    labels[title_key].format(date=date_display)
                    if total_pages == 1
                    else f"{labels[title_key].format(date=date_display)} ({idx}/{total_pages})"
                ),
                "message_kind": kind,
                "summary": page_html,
                "_telegram_payload": build_payload(page_html, request_body),
            }
            for idx, page_html in enumerate(overview_pages, start=1)
        ]

    overview_html = render_overview_html(
        important_items=important_items,
        all_items_count=all_items_count,
        date_label=date_display,
        language=lang,
        summarizer=summarizer,
        published_url=published_url,
        category_labels=category_labels,
        category_order=category_order,
    )

    overview_msg = {
        **base_vars,
        "message_title": labels["title_overview"].format(date=date_display),
        "message_kind": "overview",
        "summary": overview_html,
        "_telegram_payload": build_payload(overview_html, request_body),
    }

    item_messages: list[dict[str, Any]] = []
    grouped = _group_entries_for_telegram(
        important_items, lang, summarizer, category_labels, category_order
    )
    total_count = sum(len(entries) for _, entries in grouped)
    global_idx = 1
    for group_title, entries in grouped:
        group_total = len(entries)
        for idx, (entry_item, entry_title, entry_score, prof_name) in enumerate(entries, start=1):
            item_html = render_item_html(
                entry_item,
                profile_name=prof_name,
                group_name=group_title,
                index=idx,
                group_total=group_total,
                title=entry_title,
                score=entry_score,
                language=lang,
            )
            prof_id = (
                entry_item.processing.classification.profile
                if entry_item.processing
                else (entry_item.profile if isinstance(entry_item.profile, str) else "unclassified")
            )
            item_messages.append(
                {
                    **base_vars,
                    "message_title": f"{group_title} {idx}/{group_total} {entry_title}",
                    "message_kind": "item",
                    "item_index": global_idx,
                    "item_count": total_count,
                    "profile_item_index": idx,
                    "profile_item_count": group_total,
                    "item_profile": prof_id,
                    "item_profile_name": group_title,
                    "item_title": entry_title,
                    "item_url": str(entry_item.url),
                    "item_score": entry_score if entry_score != "?" else "",
                    "summary": item_html,
                    "_telegram_payload": build_payload(item_html, request_body),
                }
            )
            global_idx += 1

    if overview_position == "last":
        return list(reversed(item_messages)) + [overview_msg]
    return [overview_msg] + item_messages
