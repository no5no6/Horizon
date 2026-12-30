"""Score ordering and group quotas for digest selection."""

from collections.abc import Callable
from dataclasses import dataclass, field

from ..models import ContentItem, DigestConfig


@dataclass
class BalancedDigestResult:
    """Items and selection statistics from balanced digest filtering."""

    items: list[ContentItem]
    enabled: bool = False
    group_counts: dict[str, int] = field(default_factory=dict)
    group_limits: dict[str, int | None] = field(default_factory=dict)
    duplicate_categories: list[str] = field(default_factory=list)


_TAG_CATEGORY_MAP: dict[str, str] = {
    "ai上新": "ai-new",
    "福利羊毛": "deals",
    "限免羊毛": "deals",
    "大厂动作": "big-tech",
    "新鲜软硬件": "fresh-gear",
    "b圈热点": "crypto",
}


def _resolve_semantic_category(item: ContentItem, category_to_group: dict[str, str]) -> object:
    """Allow first-pass AI topic tags to route mixed-feed items into their true domain group."""
    analysis = item.processing.analysis if item.processing else None
    if analysis and analysis.tags:
        for raw_tag in analysis.tags[:2]:
            mapped = _TAG_CATEGORY_MAP.get(raw_tag.strip().lstrip("#").lower())
            if mapped and mapped in category_to_group:
                item.metadata["category"] = mapped
                return mapped
    return item.metadata.get("category")


def score_of(item: ContentItem, missing: float = -1) -> float:
    """Rank unscored items below scored items, including those scored zero."""
    analysis = item.processing.analysis if item.processing else None
    return analysis.score if analysis and analysis.score is not None else missing


def apply_balanced_digest(
    items: list[ContentItem],
    digest: DigestConfig,
    *,
    presorted: bool = False,
    warn: Callable[[str], None] | None = None,
) -> BalancedDigestResult:
    """Select in stable score order, respecting group quotas and the overall cap."""
    groups = digest.category_groups
    if not groups and digest.max_items is None and digest.default_group_limit is None:
        return BalancedDigestResult(items=items)

    category_to_group: dict[str, str] = {}
    duplicates: set[str] = set()
    for key, group in groups.items():
        for category in group.categories:
            if category_to_group.setdefault(category, key) != key:
                duplicates.add(category)

    duplicate_categories = sorted(duplicates)
    if warn is not None:
        for category in duplicate_categories:
            warn(
                f"Warning: category '{category}' is configured in multiple "
                f"groups; using '{category_to_group[category]}'."
            )

    group_limits: dict[str, int | None] = {
        key: group.limit for key, group in groups.items()
    }
    group_limits.setdefault(digest.default_group, digest.default_group_limit)
    group_counts: dict[str, int] = {}
    selected: list[ContentItem] = []
    ranked = items if presorted else sorted(items, key=score_of, reverse=True)
    for item in ranked:
        if digest.group_by == "profile":
            category = item.processing.classification.profile if item.processing else None
        else:
            category = _resolve_semantic_category(item, category_to_group)
        key = (
            category_to_group.get(category, digest.default_group)
            if isinstance(category, str)
            else digest.default_group
        )
        limit = group_limits[key]
        count = group_counts.get(key, 0)
        if limit is not None and count >= limit:
            continue

        selected.append(item)
        group_counts[key] = count + 1
        if len(selected) == digest.max_items:
            break

    return BalancedDigestResult(
        items=selected,
        enabled=True,
        group_counts=group_counts,
        group_limits=group_limits,
        duplicate_categories=duplicate_categories,
    )
