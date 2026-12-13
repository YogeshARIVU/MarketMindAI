
import re
from typing import Any

import pandas as pd


def clean_stock_data(data: pd.DataFrame) -> pd.DataFrame:
    if data is None or data.empty:
        raise ValueError("Stock data cannot be empty.")

    df = data.copy()

    # Standardize column names
    df.columns = [
        str(column).strip().title()
        for column in df.columns
    ]

    required = ["Open", "High", "Low", "Close", "Volume"]

    missing = [column for column in required if column not in df.columns]

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    # Convert values to numeric
    for column in required:
        df[column] = pd.to_numeric(
            df[column], errors="coerce"
        )

    df = df.dropna(subset=["Close"])
    df = df.sort_index()
    df = df[~df.index.duplicated(keep="last")]

    if (df["Close"] <= 0).any():
        raise ValueError("Closing prices must be positive.")

    return df


def clean_financial_data(data: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ValueError("Financial data must be a dictionary.")

    cleaned = {}

    numeric_fields = [
        "operating_profit",
        "total_debt",
        "total_equity",
        "operating_cash_flow",
        "dividend_per_share",
        "dividend_yield_percent",
        "share_price",
    ]

    for key, value in data.items():
        if key in numeric_fields:
            try:
                cleaned[key] = (
                    float(value) if value is not None else None
                )
            except (ValueError, TypeError):
                cleaned[key] = None
        elif key in ["revenue", "net_profit"]:
            values = value if isinstance(value, list) else []
            cleaned[key] = []

            for item in values:
                try:
                    cleaned[key].append(float(item))
                except (ValueError, TypeError):
                    continue
        else:
            cleaned[key] = value

    return cleaned


def clean_news_data(news: list[dict]) -> list[dict]:
    if not isinstance(news, list):
        raise ValueError("News data must be a list.")

    cleaned_news = []

    for article in news:
        if not isinstance(article, dict):
            continue

        title = re.sub(
            r"\s+", " ", str(article.get("title") or "")
        ).strip()

        if not title:
            continue

        cleaned_news.append({
            **article,
            "title": title,
            "summary": re.sub(
                r"<[^>]+>", "",
                str(article.get("summary") or "")
            ).strip(),
            "source": article.get("source"),
            "url": article.get("url"),
        })

    return cleaned_news


def clean_rbi_data(data: dict[str, Any]) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ValueError("RBI data must be a dictionary.")

    cleaned = data.copy()

    rate = cleaned.get("repo_rate_percent")

    try:
        cleaned["repo_rate_percent"] = (
            float(rate) if rate is not None else None
        )
    except (ValueError, TypeError):
        cleaned["repo_rate_percent"] = None

    return cleaned
