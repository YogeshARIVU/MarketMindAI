
from app.data.collectors.news_collector import fetch_company_news

articles = fetch_company_news("Reliance Industries", 5)

for article in articles:
    print("\nHeadline:", article["title"])
    print("Source:", article["source"])
    print("Published:", article["published_at"])
    print("URL:", article["url"])
