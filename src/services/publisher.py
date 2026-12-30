"""Publish localized digests and notify subscribers about failed runs."""

from dataclasses import dataclass, field
from datetime import datetime, timezone

from rich.console import Console

from ..ai.summarizer import DailySummarizer
from ..models import Config, ContentItem
from ..processing import ProfileRegistry
from ..storage.manager import StorageManager
from .email import EmailManager
from .pages import edition_label, save_pages_post
from .webhook import WebhookNotifier
from .wechat import WeChatNotifier


@dataclass(frozen=True)
class DeliveryCount:
    """Count recipients, webhook messages or complete WeChat digests, not chunks."""

    sent: int
    expected: int


@dataclass
class PublishedDigest:
    """A saved local digest and the outcomes of its optional destinations."""

    language: str
    pages_saved: bool
    deliveries: dict[str, DeliveryCount] = field(default_factory=dict)


def localized_items(items: list[ContentItem], language: str) -> list[ContentItem]:
    """A story can succeed in one profile or language and fail in another."""
    return [item for item in items if item.processing and language in item.processing.artifacts]


class DigestPublisher:
    def __init__(
        self,
        config: Config,
        storage: StorageManager,
        profiles: ProfileRegistry,
        console: Console,
        icons: dict[str, str],
    ):
        self.storage = storage
        self.console = console
        self.icons = icons
        self.languages = config.ai.languages
        self.summarizer = DailySummarizer(
            profile_names=profiles.names, profile_order=profiles.digest_order(config.digest)
        )
        self.email = (
            EmailManager(config.email, console=console)
            if config.email and config.email.enabled else None
        )
        cat_labels: dict[str, str] = {}
        cat_order: list[str] = []
        if config.digest.group_by == "category":
            for group_key, group_cfg in config.digest.category_groups.items():
                label = (group_cfg.name or group_key).strip()
                cat_order.append(label)
                for cat in group_cfg.categories:
                    cat_labels.setdefault(cat, label)

        self.webhook = (
            WebhookNotifier(
                config.webhook,
                console=console,
                icons=icons,
                category_labels=cat_labels or None,
                category_order=cat_order or None,
            )
            if config.webhook and config.webhook.enabled else None
        )
        self.wechat = (
            WeChatNotifier(config.wechat, storage, console=console, icons=icons)
            if config.wechat and config.wechat.enabled else None
        )

    def check_subscriptions(self) -> None:
        if self.email and self.email.config.imap_enabled:
            self.console.print(f"{self.icons['email']} Checking for new email subscriptions...")
            self.email.check_subscriptions(self.storage)

    async def publish(
        self,
        items: list[ContentItem],
        *,
        total_fetched: int,
        date: str,
        edition: str | None = None,
    ) -> list[PublishedDigest]:
        published = []
        for lang in self.languages:
            localized = localized_items(items, lang)
            label = edition_label(edition, lang)
            summary_date = f"{date} {label}" if label else date
            summary = await self.summarizer.generate_summary(localized, summary_date, total_fetched, language=lang)
            if edition:
                path = self.storage.save_daily_summary(date, summary, language=lang, edition=edition)
            else:
                path = self.storage.save_daily_summary(date, summary, language=lang)
            self.console.print(f"{self.icons['save']} Saved {lang.upper()} summary to: {path}\n", markup=False)
            digest = PublishedDigest(lang, pages_saved=self._publish_pages(summary, date, lang, edition=edition))
            published.append(digest)

            if self.email:
                self.console.print(f"{self.icons['email']} Sending {lang.upper()} email summary...", markup=False)
                subject = f"Horizon Summary ({lang.upper()}) - {summary_date}"
                subscribers = self.storage.load_subscribers()
                sent = self.email.send_daily_summary(summary, subject, subscribers, language=lang)
                digest.deliveries["Email"] = DeliveryCount(sent, len(subscribers))
            if self.webhook:
                webhook_kwargs = {
                    "summary": summary,
                    "important_items": localized,
                    "all_items_count": total_fetched,
                    "date": date,
                    "lang": lang,
                    "summarizer": self.summarizer,
                }
                if edition:
                    webhook_kwargs["edition"] = edition
                messages = await self.webhook.send_daily_summary(**webhook_kwargs)
                digest.deliveries["Webhook"] = DeliveryCount(sum(m.sent for m in messages), len(messages))
            if self.wechat:
                result = await self.wechat.send_daily_summary(summary, lang)
                digest.deliveries["WeChat"] = DeliveryCount(int(result.sent), 0 if result.language_filtered else 1)
        return published

    def _publish_pages(
        self,
        summary: str,
        date: str,
        lang: str,
        edition: str | None = None,
    ) -> bool:
        # The local archive is required, but a failed Pages copy must not block delivery.
        try:
            if edition:
                path = save_pages_post(summary, date, lang, edition=edition)
            else:
                path = save_pages_post(summary, date, lang)
        except (OSError, ValueError) as exc:
            self.console.print(
                f"{self.icons['warning']} Failed to copy {lang.upper()} summary to docs/: {exc}\n",
                style="yellow", markup=False,
            )
            return False
        self.console.print(f"{self.icons['document']} Copied {lang.upper()} summary to GitHub Pages: {path}\n", markup=False)
        return True

    async def notify_failure(self, error: Exception) -> None:
        date = datetime.now(timezone.utc).date().isoformat()
        for notifier in (self.webhook, self.wechat):
            if notifier:
                await notifier.send_failure(date=date, error_message=str(error))
