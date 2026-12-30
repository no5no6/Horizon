"""Unit tests for Telegram HTML webhook delivery and twice-daily editions."""

import asyncio
import json
from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import AsyncMock

import httpx
import pytest

from src.ai.summarizer import DailySummarizer
from src.models import (
    ArtifactSource,
    ClassificationResult,
    ContentAnalysis,
    ContentArtifact,
    ContentBlock,
    ContentItem,
    ProcessingResult,
    SourceType,
    WebhookConfig,
)
from src.processing.history import _read_entries
from src.services import pages, telegram
from src.services.webhook import WebhookDeliveryStatus, WebhookNotifier, redact_url
from src.storage.manager import StorageManager


def _sample_news_item() -> ContentItem:
    return ContentItem(
        id="hackernews:story:101",
        source_type=SourceType.HACKERNEWS,
        title="Vite 7 Released with Rolldown Bundler",
        url="https://vitejs.dev/blog/announcing-vite7",
        author="yyx990803",
        published_at=datetime(2026, 12, 29, 0, 15, tzinfo=timezone.utc),
        metadata={"discussion_url": "https://news.ycombinator.com/item?id=101"},
        profile="tech-news",
        processing=ProcessingResult(
            classification=ClassificationResult(profile="tech-news", method="source_override"),
            analysis=ContentAnalysis(
                score=9.2,
                reason="Major frontend bundler release",
                summary="Vite 7 ships with Rust-based Rolldown.",
                tags=["Vite", "Vue", "TypeScript"],
            ),
            artifacts={
                "zh": ContentArtifact(
                    language="zh",
                    title="Vite 7 正式发布：默认切换至 Rolldown 打包器",
                    blocks=[
                        ContentBlock(
                            id="summary",
                            title="核心进展",
                            content="Vite 7 正式将底层生产构建切换为 Rust 编写的 Rolldown，大型工程构建耗时降低 70%。",
                            primary=True,
                        ),
                        ContentBlock(
                            id="background",
                            title="背景脉络",
                            content="此前开发与生产分别依赖 esbuild 与 Rollup，双引擎差异长期带来插件兼容成本。",
                        ),
                        ContentBlock(
                            id="community_discussion",
                            title="社区讨论",
                            content="HN 评论区普遍肯定构建提速，同时也关注自定义 Rollup 插件迁移细节。",
                        ),
                    ],
                    sources=[
                        ArtifactSource(
                            id="ref-1",
                            title="Rolldown Architecture Guide",
                            url="https://rolldown.rs/guide",
                        )
                    ],
                )
            },
        ),
    )


def _sample_blog_item() -> ContentItem:
    """tech-blog profile items have no primary=True block."""
    return ContentItem(
        id="rss:2ality:202",
        source_type=SourceType.RSS,
        title="Deep Dive into TypeScript Isolated Declarations",
        url="https://2ality.com/2026/12/isolated-declarations.html",
        author="Axel Rauschmayer",
        published_at=datetime(2026, 12, 29, 1, 0, tzinfo=timezone.utc),
        metadata={"feed_name": "2ality"},
        profile="tech-blog",
        processing=ProcessingResult(
            classification=ClassificationResult(profile="tech-blog", method="source_override"),
            analysis=ContentAnalysis(
                score=8.0,
                reason="Practical TypeScript build speedup guide",
                summary="How isolatedDeclarations parallelizes .d.ts generation.",
                tags=["TypeScript", "Monorepo"],
            ),
            artifacts={
                "zh": ContentArtifact(
                    language="zh",
                    title="深入解析 TypeScript Isolated Declarations 类型并行生成",
                    blocks=[
                        ContentBlock(
                            id="background",
                            title="问题背景",
                            content="大型 Monorepo 中跨包类型推导迫使 tsc 串行构建，成为前端 CI 的主要瓶颈。",
                        ),
                        ContentBlock(
                            id="solution",
                            title="技术方案",
                            content="开启 isolatedDeclarations 强制导出函数显式标注返回类型，让 Oxc/swc 直接并行产出 .d.ts。",
                        ),
                        ContentBlock(
                            id="takeaway",
                            title="可迁移经验",
                            content="适合包数量超过 10 个的组件库或全栈仓库渐进开启。",
                        ),
                    ],
                )
            },
        ),
    )


def test_redact_telegram_bot_token_in_url():
    raw = "https://api.telegram.org/bot123456789:AAH_secret-Token_xyz/sendMessage?chat_id=-100123"
    assert redact_url(raw) == "https://api.telegram.org/bot<redacted>/sendMessage"


def test_telegram_messages_render_collapsible_html_and_pages_link(monkeypatch):
    monkeypatch.setenv("TEST_TG_URL", "https://api.telegram.org/bot123:ABC/sendMessage")
    cfg = WebhookConfig(
        enabled=True,
        url_env="TEST_TG_URL",
        platform="telegram",
        delivery="summary_and_items",
        overview_position="last",
        languages=["zh"],
        published_url="https://demo.github.io/Horizon/#{year}/#{month}/#{day}/#{post_slug}-#{language}.html",
        request_body={"chat_id": "-100987654321"},
    )
    notifier = WebhookNotifier(cfg)
    summarizer = DailySummarizer(
        profile_names={"tech-news": {"zh": "科技新闻"}, "tech-blog": {"zh": "科技博客"}},
        profile_order=["tech-news", "tech-blog"],
    )
    items = [_sample_news_item(), _sample_blog_item()]

    messages = notifier.build_daily_summary_messages(
        summary="# placeholder",
        important_items=items,
        all_items_count=85,
        date="2026-12-29",
        lang="zh",
        summarizer=summarizer,
        edition="morning",
    )

    assert len(messages) == 3
    # overview_position="last" puts items first (reversed) and overview last
    assert [m["message_kind"] for m in messages] == ["item", "item", "overview"]

    blog_payload = messages[0]["_telegram_payload"]
    news_payload = messages[1]["_telegram_payload"]
    overview_payload = messages[2]["_telegram_payload"]

    for payload in (blog_payload, news_payload, overview_payload):
        assert payload["chat_id"] == "-100987654321"
        assert payload["parse_mode"] == "HTML"
        assert payload["link_preview_options"] == {"is_disabled": True}
        assert telegram.visible_utf16_len(payload["text"]) <= telegram.TELEGRAM_UTF16_LIMIT

    # News item checks: visible primary summary + expandable secondary details
    assert '<a href="https://vitejs.dev/blog/announcing-vite7"><b>' in news_payload["text"]
    assert "<blockquote expandable>" in news_payload["text"]
    assert "背景脉络" in news_payload["text"]
    assert "Rolldown Architecture Guide" in news_payload["text"]
    assert "<code>#Vite</code>" in news_payload["text"]
    assert "https://news.ycombinator.com/item?id=101" in news_payload["text"]

    # Blog item without primary=True still shows first block up front and folds the rest
    assert "【问题背景】" in blog_payload["text"]
    assert "<blockquote expandable>" in blog_payload["text"]
    assert "「技术方案」" in blog_payload["text"]

    # Overview includes morning edition title and resolved morning-summary GitHub Pages link
    assert "2026-12-29 早报" in overview_payload["text"]
    assert "https://demo.github.io/Horizon/2026/12/29/morning-summary-zh.html" in overview_payload["text"]


def test_telegram_overlong_item_stays_within_4096_utf16_units():
    item = _sample_news_item()
    huge = "🚀前端与AI深度解读 " * 600
    item.processing.artifacts["zh"].blocks[0].content = huge
    item.processing.artifacts["zh"].blocks[1].content = huge
    rendered = telegram.render_item_html(
        item,
        profile_name="科技新闻",
        index=1,
        group_total=1,
        title=item.title,
        score=9.0,
        language="zh",
    )
    assert telegram.visible_utf16_len(rendered) <= telegram.TELEGRAM_UTF16_LIMIT
    assert rendered.count("<blockquote expandable>") == rendered.count("</blockquote>")


def test_telegram_error_body_and_429_retry(monkeypatch):
    monkeypatch.setenv("TEST_TG_URL", "https://api.telegram.org/bot123:ABC/sendMessage")
    async def resolve(hostname, port):
        return {"149.154.167.220"}

    monkeypatch.setattr("src.common.url_security._resolve_hostname", resolve)
    monkeypatch.setattr("asyncio.sleep", AsyncMock())

    cfg = WebhookConfig(
        enabled=True,
        url_env="TEST_TG_URL",
        platform="telegram",
        request_body={"chat_id": "12345"},
    )
    notifier = WebhookNotifier(cfg)

    responses = [
        httpx.Response(
            429,
            json={"ok": False, "error_code": 429, "parameters": {"retry_after": 2}},
        ),
        httpx.Response(200, json={"ok": True, "result": {"message_id": 1}}),
    ]
    monkeypatch.setattr("src.services.webhook.safe_request", AsyncMock(side_effect=responses))

    result = asyncio.run(notifier.notify({"message_title": "Test", "summary": "Hello <world> & friends"}))
    assert result.status == WebhookDeliveryStatus.SUCCESS

    bad_resp = httpx.Response(
        200,
        json={"ok": False, "error_code": 400, "description": "Bad Request: chat not found"},
    )
    monkeypatch.setattr("src.services.webhook.safe_request", AsyncMock(return_value=bad_resp))
    failed = asyncio.run(notifier.notify({"message_title": "Test", "summary": "Hello"}))
    assert failed.status == WebhookDeliveryStatus.PLATFORM_FAILURE
    assert "chat not found" in (failed.detail or "")


def test_morning_and_evening_editions_coexist_in_storage_pages_and_history(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    storage = StorageManager(str(tmp_path / "data"))

    am_md = (
        "# Horizon 每日速递 - 2026-12-29 早报\n\n"
        "## 科技新闻\n\n"
        "### [早间发布 Vue 3.6](https://example.com/vue36) ⭐️ 8.8/10\n\n"
        "早报摘要内容。\n\n---\n"
    )
    pm_md = (
        "# Horizon 每日速递 - 2026-12-29 晚报\n\n"
        "## 科技新闻\n\n"
        "### [晚间发布 Gemini 新模型](https://example.com/gemini) ⭐️ 9.1/10\n\n"
        "晚报摘要内容。\n\n---\n"
    )

    am_archive = storage.save_daily_summary("2026-12-29", am_md, language="zh", edition="morning")
    pm_archive = storage.save_daily_summary("2026-12-29", pm_md, language="zh", edition="evening")
    am_post = pages.save_pages_post(am_md, "2026-12-29", "zh", edition="morning")
    pm_post = pages.save_pages_post(pm_md, "2026-12-29", "zh", edition="evening")

    assert am_archive.name == "horizon-2026-12-29-morning-zh.md"
    assert pm_archive.name == "horizon-2026-12-29-evening-zh.md"
    assert am_archive.exists() and pm_archive.exists()

    assert am_post.name == "2026-12-29-morning-summary-zh.md"
    assert pm_post.name == "2026-12-29-evening-summary-zh.md"
    assert 'edition_label: "早报"' in am_post.read_text(encoding="utf-8")
    assert 'edition_label: "晚报"' in pm_post.read_text(encoding="utf-8")

    # Verify history_search indexes both morning and evening summaries from the same day
    entries = _read_entries(storage.summaries_dir)
    assert {e.url for e in entries} == {"https://example.com/vue36", "https://example.com/gemini"}


def test_telegram_summary_only_list_mode_handles_50_items_and_semantic_tag_routing(monkeypatch):
    from src.models import CategoryGroupConfig, DigestConfig
    from src.processing.filtering import apply_balanced_digest

    monkeypatch.setenv("TEST_TG_URL", "https://api.telegram.org/bot123:ABC/sendMessage")
    digest_cfg = DigestConfig(
        max_items=50,
        category_groups={
            "deals": CategoryGroupConfig(name="🎁 福利与限免羊毛", limit=15, categories=["deals"]),
            "big-tech": CategoryGroupConfig(name="🚀 大厂创新与大动作", limit=20, categories=["big-tech"]),
            "fresh-gear": CategoryGroupConfig(name="✨ 新鲜硬件与酷软", limit=25, categories=["fresh-gear"]),
        },
    )

    items: list[ContentItem] = []
    for idx in range(50):
        base = _sample_news_item().model_copy(deep=True)
        base.id = f"rss:test:{idx}"
        base.url = f"https://example.com/item-{idx}"
        # Even if source was fresh-gear, AI first tag "福利羊毛" routes first 5 items to deals
        base.metadata = {"category": "fresh-gear"}
        tag0 = "福利羊毛" if idx < 5 else ("大厂动作" if idx < 25 else "新鲜软硬件")
        base.processing.analysis.tags = [tag0, "test"]
        base.processing.artifacts["zh"].title = f"测试精选标题第 {idx + 1} 条资讯速览"
        items.append(base)

    balanced = apply_balanced_digest(items, digest_cfg)
    assert len(balanced.items) == 50
    assert balanced.group_counts["deals"] == 5
    assert balanced.group_counts["big-tech"] == 20
    assert balanced.group_counts["fresh-gear"] == 25

    cfg = WebhookConfig(
        enabled=True,
        url_env="TEST_TG_URL",
        platform="telegram",
        delivery="summary",
        languages=["zh"],
        request_body={"chat_id": "8596535692"},
    )
    cat_labels = {
        "deals": "🎁 福利与限免羊毛",
        "big-tech": "🚀 大厂创新与大动作",
        "fresh-gear": "✨ 新鲜硬件与酷软",
    }
    notifier = WebhookNotifier(
        cfg,
        category_labels=cat_labels,
        category_order=list(cat_labels.values()),
    )
    messages = notifier.build_daily_summary_messages(
        summary="# placeholder",
        important_items=balanced.items,
        all_items_count=420,
        date="2026-12-30",
        lang="zh",
        summarizer=DailySummarizer(),
        edition="morning",
    )

    # No individual "item" detail cards are emitted; only compact list card(s)
    assert all(m["message_kind"] == "summary" for m in messages)
    combined_html = "\n".join(m["_telegram_payload"]["text"] for m in messages)
    for m in messages:
        assert telegram.visible_utf16_len(m["_telegram_payload"]["text"]) <= telegram.TELEGRAM_UTF16_LIMIT
    for idx in range(50):
        assert f"https://example.com/item-{idx}" in combined_html
    assert "🎁 福利与限免羊毛" in combined_html
    assert "🚀 大厂创新与大动作" in combined_html
    assert "✨ 新鲜硬件与酷软" in combined_html

