
import re
from typing import Any


POSITIVE_WORDS = {
    "growth", "profit", "profits", "surge", "strong", "increase",
    "increased", "improve", "improved", "expansion", "success",
    "record", "revenue", "partnership", "contract", "approval",
    "upgrade", "beat", "outperform", "dividend", "innovation",
    "acquisition", "recovery", "positive", "bullish", "breakthrough",
}

NEGATIVE_WORDS = {
    "loss", "losses", "decline", "declined", "fall", "fell",
    "drop", "dropped", "weak", "weakness", "debt", "default",
    "fraud", "investigation", "penalty", "lawsuit", "warning",
    "downgrade", "miss", "underperform", "crisis", "risk",
    "negative", "bearish", "bankruptcy", "layoff", "layoffs",
}

NEGATION_WORDS = {
    "not", "no", "never", "without", "hardly", "unlikely"
}


def analyze_article(article: dict[str, Any]) -> dict[str, Any]:
    title = str(article.get("title") or "")
    summary = str(article.get("summary") or "")
    content = str(article.get("content") or "")

    text = f"{title} {summary} {content}".lower()
    words = re.findall(r"[a-z]+", text)

    positive_count = 0
    negative_count = 0

    for index, word in enumerate(words):
        if word in POSITIVE_WORDS:
            is_negated = any(
                previous in NEGATION_WORDS
                for previous in words[max(0, index - 3):index]
            )

            if is_negated:
                negative_count += 1
            else:
                positive_count += 1

        elif word in NEGATIVE_WORDS:
            is_negated = any(
                previous in NEGATION_WORDS
                for previous in words[max(0, index - 3):index]
            )

            if is_negated:
                positive_count += 1
            else:
                negative_count += 1

    total = positive_count + negative_count

    score = (
        (positive_count - negative_count) / total
        if total > 0 else 0.0
    )

    if score > 0.15:
        sentiment = "POSITIVE"
    elif score < -0.15:
        sentiment = "NEGATIVE"
    else:
        sentiment = "NEUTRAL"

    return {
        "title": title,
        "sentiment": sentiment,
        "sentiment_score": round(score, 3),
        "positive_words": positive_count,
        "negative_words": negative_count,
        "source": article.get("source"),
        "published_at": article.get("published_at"),
        "url": article.get("url"),
    }


def analyze_news_sentiment(
    articles: list[dict[str, Any]]
) -> dict[str, Any]:

    if not articles:
        return {
            "overall_sentiment": "INSUFFICIENT_DATA",
            "overall_score": 0.0,
            "total_articles": 0,
            "positive_articles": 0,
            "negative_articles": 0,
            "neutral_articles": 0,
            "articles": [],
        }

    results = [analyze_article(article) for article in articles]

    positive = sum(
        item["sentiment"] == "POSITIVE" for item in results
    )
    negative = sum(
        item["sentiment"] == "NEGATIVE" for item in results
    )
    neutral = sum(
        item["sentiment"] == "NEUTRAL" for item in results
    )

    scores = [item["sentiment_score"] for item in results]
    overall_score = sum(scores) / len(scores)

    if overall_score > 0.15:
        overall_sentiment = "POSITIVE"
    elif overall_score < -0.15:
        overall_sentiment = "NEGATIVE"
    else:
        overall_sentiment = "NEUTRAL"

    return {
        "overall_sentiment": overall_sentiment,
        "overall_score": round(overall_score, 3),
        "total_articles": len(results),
        "positive_articles": positive,
        "negative_articles": negative,
        "neutral_articles": neutral,
        "articles": results,
    }
