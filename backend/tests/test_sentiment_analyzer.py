
from app.analysis.sentiment.sentiment_analyzer import (
    analyze_news_sentiment,
)


def test_positive_news():
    articles = [
        {
            "title": "Company reports strong revenue growth and profit",
            "summary": "Business expansion and successful partnership",
        }
    ]

    result = analyze_news_sentiment(articles)

    assert result["overall_sentiment"] == "POSITIVE"
    assert result["positive_articles"] == 1


def test_negative_news():
    articles = [
        {
            "title": "Company reports major losses and declining revenue",
            "summary": "Debt and financial weakness increase",
        }
    ]

    result = analyze_news_sentiment(articles)

    assert result["overall_sentiment"] == "NEGATIVE"
    assert result["negative_articles"] == 1


def test_neutral_news():
    articles = [
        {
            "title": "Company announces its annual general meeting",
            "summary": "Meeting scheduled for next month",
        }
    ]

    result = analyze_news_sentiment(articles)

    assert result["overall_sentiment"] == "NEUTRAL"


def test_empty_news():
    result = analyze_news_sentiment([])

    assert result["overall_sentiment"] == "INSUFFICIENT_DATA"
    assert result["total_articles"] == 0
