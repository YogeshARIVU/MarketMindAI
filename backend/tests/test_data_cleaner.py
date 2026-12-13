
import pandas as pd
import pytest

from app.data.processors.data_cleaner import (
    clean_stock_data,
    clean_financial_data,
    clean_news_data,
    clean_rbi_data,
)


def test_clean_stock_data():
    data = pd.DataFrame({
        "open": ["100", "110"],
        "high": ["115", "120"],
        "low": ["95", "105"],
        "close": ["108", "115"],
        "volume": ["1000", "2000"],
    })

    result = clean_stock_data(data)

    assert result["Close"].dtype == "int64"
    assert len(result) == 2


def test_clean_financial_data():
    data = {
        "revenue": ["1000", "800"],
        "net_profit": ["200", "150"],
        "total_debt": "500",
        "total_equity": "1000",
    }

    result = clean_financial_data(data)

    assert result["revenue"] == [1000.0, 800.0]
    assert result["total_debt"] == 500.0


def test_clean_news_data():
    news = [
        {
            "title": "  Company   announces growth ",
            "summary": "<p>Revenue increased</p>",
        },
        {"title": ""},
    ]

    result = clean_news_data(news)

    assert len(result) == 1
    assert result[0]["title"] == "Company announces growth"
    assert result[0]["summary"] == "Revenue increased"


def test_clean_rbi_data():
    result = clean_rbi_data({
        "repo_rate_percent": "5.25",
        "status": "SOURCE_REACHABLE"
    })

    assert result["repo_rate_percent"] == 5.25


def test_empty_stock_data():
    with pytest.raises(ValueError):
        clean_stock_data(pd.DataFrame())
