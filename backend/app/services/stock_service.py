
import pandas as pd

from app.data.collectors.stock_collector import fetch_stock_history
from app.data.collectors.financial_collector import fetch_financial_data
from app.data.processors.data_cleaner import (
    clean_stock_data,
    clean_financial_data,
)
from app.analysis.fundamental.financial_metrics import (
    calculate_fundamental_metrics,
)


def get_stock_data(
    symbol: str,
    period: str = "1y",
    interval: str = "1d",
) -> dict:

    symbol = symbol.strip().upper()

    # 1. Fetch historical stock prices
    history = fetch_stock_history(
        symbol=symbol,
        period=period,
        interval=interval,
    )

    # 2. Clean stock price data
    history = clean_stock_data(history)

    # 3. Convert DataFrame into a list of dictionaries
    history_df = history.reset_index()

    if "Date" not in history_df.columns:
        history_df.rename(
            columns={history_df.columns[0]: "Date"},
            inplace=True,
        )

    price_history = []

    for record in history_df.to_dict(orient="records"):
        cleaned_record = {}

        for key, value in record.items():
            if pd.isna(value):
                cleaned_record[key] = None
            elif isinstance(value, pd.Timestamp):
                cleaned_record[key] = value.isoformat()
            elif hasattr(value, "item"):
                cleaned_record[key] = value.item()
            else:
                cleaned_record[key] = value

        price_history.append(cleaned_record)

    # 4. Fetch company financial information
    fundamentals = fetch_financial_data(symbol)

    # 5. Clean financial information
    fundamentals = clean_financial_data(fundamentals)

    # 6. Get the latest stock price
    current_price = (
        fundamentals.get("share_price")
        or price_history[-1]["Close"]
    )

    fundamentals["share_price"] = current_price

    # 7. Calculate fundamental metrics
    metrics = calculate_fundamental_metrics(fundamentals)

    fundamentals.update(metrics)

    # GrowthAgent expects this field name
    fundamentals["profit_growth_percent"] = metrics[
        "net_profit_growth_percent"
    ]

    return {
        "symbol": symbol,
        "company_name": fundamentals.get("company_name"),
        "current_price": current_price,
        "price_history": price_history,
        "fundamentals": fundamentals,
        "data_source": "Yahoo Finance",
    }
