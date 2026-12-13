
import numpy as np
import pandas as pd


def calculate_indicators(data: pd.DataFrame) -> pd.DataFrame:
    """
    Calculate technical indicators from historical OHLCV stock data.

    Required columns:
        Open, High, Low, Close, Volume
    """

    if data is None or data.empty:
        raise ValueError("Stock price data cannot be empty.")

    df = data.copy()
    df.columns = [str(column).title() for column in df.columns]

    if "Close" not in df.columns:
        raise ValueError("Stock data must contain a Close column.")

    df["Close"] = pd.to_numeric(df["Close"], errors="coerce")
    df = df.dropna(subset=["Close"]).sort_index()

    if (df["Close"] <= 0).any():
        raise ValueError("Closing prices must be positive.")

    close = df["Close"]

    # Simple Moving Averages
    df["SMA_20"] = close.rolling(window=20).mean()
    df["SMA_50"] = close.rolling(window=50).mean()
    df["SMA_200"] = close.rolling(window=200).mean()

    # Exponential Moving Averages
    df["EMA_20"] = close.ewm(span=20, adjust=False).mean()
    df["EMA_50"] = close.ewm(span=50, adjust=False).mean()

    # RSI (14 periods)
    delta = close.diff()

    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)

    average_gain = gain.ewm(
        alpha=1 / 14, min_periods=14, adjust=False
    ).mean()

    average_loss = loss.ewm(
        alpha=1 / 14, min_periods=14, adjust=False
    ).mean()

    relative_strength = average_gain / average_loss

    df["RSI_14"] = 100 - (100 / (1 + relative_strength))

    # Handle edge cases
    df.loc[
        (average_loss == 0) & (average_gain > 0), "RSI_14"
    ] = 100

    df.loc[
        (average_gain == 0) & (average_loss > 0), "RSI_14"
    ] = 0

    df.loc[
        (average_gain == 0) & (average_loss == 0), "RSI_14"
    ] = 50

    # MACD
    ema_12 = close.ewm(span=12, adjust=False).mean()
    ema_26 = close.ewm(span=26, adjust=False).mean()

    df["MACD"] = ema_12 - ema_26
    df["MACD_SIGNAL"] = df["MACD"].ewm(
        span=9, adjust=False
    ).mean()

    df["MACD_HISTOGRAM"] = (
        df["MACD"] - df["MACD_SIGNAL"]
    )

    # Daily percentage returns
    df["DAILY_RETURN"] = close.pct_change()

    # Annualized historical volatility (20 trading days)
    df["VOLATILITY_20"] = (
        df["DAILY_RETURN"].rolling(20).std() * np.sqrt(252)
    )

    # Trend classification
    df["TREND"] = np.select(
        [
            (close > df["SMA_50"]) & (df["SMA_50"] > df["SMA_200"]),
            (close < df["SMA_50"]) & (df["SMA_50"] < df["SMA_200"]),
        ],
        [
            "BULLISH",
            "BEARISH",
        ],
        default="SIDEWAYS_OR_UNCONFIRMED",
    )

    return df


def get_latest_indicators(data: pd.DataFrame) -> dict:
    """Return the latest calculated indicator values."""

    if data is None or data.empty:
        raise ValueError("Indicator data cannot be empty.")

    latest = data.iloc[-1]

    result = {
        "current_price": latest["Close"],
        "sma_20": latest["SMA_20"],
        "sma_50": latest["SMA_50"],
        "sma_200": latest["SMA_200"],
        "ema_20": latest["EMA_20"],
        "ema_50": latest["EMA_50"],
        "rsi_14": latest["RSI_14"],
        "macd": latest["MACD"],
        "macd_signal": latest["MACD_SIGNAL"],
        "macd_histogram": latest["MACD_HISTOGRAM"],
        "daily_return": latest["DAILY_RETURN"],
        "annualized_volatility": latest["VOLATILITY_20"],
        "trend": latest["TREND"],
    }

    # Convert NumPy values to standard Python values.
    # Replace unavailable values with None.
    return {
        key: None if pd.isna(value) else float(value)
        if isinstance(value, (np.integer, np.floating))
        else value
        for key, value in result.items()
    }
