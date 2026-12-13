
import logging
import re
from datetime import datetime, timezone
from html import unescape
from urllib.parse import quote

import feedparser

logger = logging.getLogger(__name__)


def get_value(item, key, default=None):
    """Support both dictionaries and feedparser objects."""
    if isinstance(item, dict):
        return item.get(key, default)

    return getattr(item, key, default)


def fetch_company_news(
    company_name: str,
    max_articles: int = 15
) -> list[dict]:

    if not company_name or not company_name.strip():
        raise ValueError("Company name cannot be empty.")

    if max_articles < 1:
        raise ValueError("max_articles must be greater than zero.")

    query = quote(f'"{company_name.strip()}" stock company India')

    url = (
        "https://news.google.com/rss/search?"
        f"q={query}&hl=en-IN&gl=IN&ceid=IN:en"
    )

    try:
        feed = feedparser.parse(url)

        bozo = get_value(feed, "bozo", False)
        entries = get_value(feed, "entries", [])

        if bozo and not entries:
            raise RuntimeError(
                "Unable to read the news RSS feed."
            )

        articles = []

        for entry in entries[:max_articles]:

            title = get_value(entry, "title", "")

            if not title:
                continue

            summary = get_value(entry, "summary", "")
            summary = re.sub(r"<[^>]+>", "", str(summary))
            summary = unescape(summary).strip()

            published = (
                get_value(entry, "published")
                or get_value(entry, "updated")
            )

            source_info = get_value(entry, "source", {})
            source = get_value(source_info, "title", "Unknown")

            articles.append({
                "title": str(title).strip(),
                "summary": summary,
                "source": source,
                "url": get_value(entry, "link", ""),
                "published_at": published,
                "collected_at": datetime.now(
                    timezone.utc
                ).isoformat(),
                "data_source": "Google News RSS"
            })

        logger.info(
            "Collected %s articles for %s",
            len(articles),
            company_name
        )

        return articles

    except Exception:
        logger.exception(
            "News collection failed for %s",
            company_name
        )
        raise
