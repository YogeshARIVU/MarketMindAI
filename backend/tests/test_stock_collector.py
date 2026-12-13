
import pandas as pd
import pytest

from unittest.mock import patch

from app.data.collectors.stock_collector import fetch_stock_history


def test_fetch_stock_history_success():
    sample_data = pd.DataFrame(
        {
            "Open": [100, 105],
            "High": [110, 115],
            "Low": [95, 100],
            "Close": [108, 112],
            "Volume": [10000, 12000],
        },
        index=pd.to_datetime(
            ["2026-01-01", "2026-01-02"]
        )
    )

    with patch(
        "app.data.collectors.stock_collector.yf.download",
        return_value=sample_data
    ):
        result = fetch_stock_history("RELIANCE.NS")

    assert len(result) == 2
    assert "Close" in result.columns
    assert result["Close"].iloc[-1] == 112


def test_fetch_stock_history_empty_data():
    with patch(
        "app.data.collectors.stock_collector.yf.download",
        return_value=pd.DataFrame()
    ):
        with pytest.raises(ValueError):
            fetch_stock_history("INVALID.NS")


def test_fetch_stock_history_empty_symbol():
    with pytest.raises(ValueError):
        fetch_stock_history("")
