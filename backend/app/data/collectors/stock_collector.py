
import logging

import pandas as pd
import yfinance as yf

logger = logging.getLogger(__name__)


def fetch_stock_history(
    symbol: str,
    period: str = "1y",
    interval: str = "1d"
) -> pd.DataFrame:
    """
    Fetch historical stock prices using Yahoo Finance.

    Examples:
        RELIANCE.NS  -> NSE
        TCS.NS       -> NSE
        INFY.NS      -> NSE
        TCS.BO       -> BSE
    """

    if not symbol or not symbol.strip():
        raise ValueError("Stock symbol cannot be empty.")

    symbol = symbol.strip().upper()

    try:
        data = yf.download(
            tickers=symbol,
            period=period,
            interval=interval,
            auto_adjust=True,
            progress=False,
            threads=False
        )

        if data is None or data.empty:
            raise ValueError(
                f"No historical data found for {symbol}."
            )

        # Handle newer yfinance MultiIndex columns.
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)

        data.columns = [
            str(column).strip().title()
            for column in data.columns
        ]

        required_columns = ["Open", "High", "Low", "Close", "Volume"]

        missing = [
            column for column in required_columns
            if column not in data.columns
        ]

        if missing:
            raise ValueError(
                f"Missing stock data columns: {missing}"
            )

        data = data[required_columns].copy()

        for column in required_columns:
            data[column] = pd.to_numeric(
                data[column], errors="coerce"
            )

        data = data.dropna(subset=["Close"]).sort_index()

        if data.empty:
            raise ValueError("No valid closing prices received.")

        if (data["Close"] <= 0).any():
            raise ValueError("Invalid closing prices received.")

        data.index = pd.to_datetime(data.index)

        logger.info(
            "Fetched %s historical records for %s",
            len(data),
            symbol
        )

        return data

    except Exception:
        logger.exception("Stock data collection failed for %s", symbol)
        raise
