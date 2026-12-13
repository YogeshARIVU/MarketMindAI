
from app.data.collectors.news_collector import fetch_company_news
from app.data.processors.data_cleaner import clean_news_data


def get_company_news(
    company_name: str,
    max_articles: int = 15,
) -> dict:

    if not company_name or not company_name.strip():
        raise ValueError("Company name cannot be empty.")

    news = fetch_company_news(
        company_name=company_name.strip(),
        max_articles=max_articles,
    )

    cleaned_news = clean_news_data(news)

    return {
        "company_name": company_name.strip(),
        "total_articles": len(cleaned_news),
        "news": cleaned_news,
        "data_source": "Google News RSS",
    }
