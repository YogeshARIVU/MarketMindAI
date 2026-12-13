
import numpy as np
import pandas as pd

from app.analysis.technical.indicators import (
    calculate_indicators,
    get_latest_indicators,
)


def test_technical_indicators():
    dates = pd.date_range(
        start="2025-01-01",
        periods=250,
        freq="B"
    )

    prices = np.linspace(100, 200, 250)

    data = pd.DataFrame(
        {
            "Open": prices - 1,
            "High": prices + 2,
            "Low": prices - 2,
            "Close": prices,
            "Volume": np.full(250, 100000),
        },
        index=dates,
    )

    result = calculate_indicators(data)

    assert "SMA_20" in result.columns
    assert "SMA_50" in result.columns
    assert "SMA_200" in result.columns
    assert "RSI_14" in result.columns
    assert "MACD" in result.columns

    latest = get_latest_indicators(result)

    assert latest["current_price"] == 200.0
    assert latest["rsi_14"] is not None
    assert latest["trend"] == "BULLISH"
