
from unittest.mock import patch

import pytest

from app.data.collectors.news_collector import fetch_company_news


def test_fetch_company_news_success():
    mock_feed = {
        "bozo": False,
        "entries": [
            {
                "title": "Company announces major expansion",
                "summary": "<p>Company plans new investment.</p>",
                "link": "https://example.com/news",
                "published": "Fri, 11 Dec 2026 10:00:00 GMT",
                "source": {"title": "Example News"}
            }
        ]
    }

    with patch(
        "app.data.collectors.news_collector.feedparser.parse",
        return_value=mock_feed
    ):
        result = fetch_company_news("Reliance", 5)

    assert len(result) == 1
    assert result[0]["title"] == "Company announces major expansion"
    assert result[0]["source"] == "Example News"
    assert "<p>" not in result[0]["summary"]


def test_empty_company_name():
    with pytest.raises(ValueError):
        fetch_company_news("")


def test_invalid_article_limit():
    with pytest.raises(ValueError):
        fetch_company_news("Reliance", 0)
