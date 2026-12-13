
from app.data.collectors.stock_collector import fetch_stock_history

data = fetch_stock_history("RELIANCE.NS", period="1y")

print("\nLatest stock records:")
print(data.tail())

print("\nTotal records:", len(data))
print("\nLatest closing price:", data["Close"].iloc[-1])
