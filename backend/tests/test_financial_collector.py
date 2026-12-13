
from unittest.mock import patch

import pandas as pd
import pytest

from app.data.collectors.financial_collector import fetch_financial_data


def test_fetch_financial_data_success():
    income = pd.DataFrame(
        {
            "2026": [1000, 200, 300],
        },
        index=["Total Revenue", "Net Income", "Operating Income"]
    )

    balance = pd.DataFrame(
        {
            "2026": [500, 1000],
        },
        index=["Total Debt", "Stockholders Equity"]
    )

    cashflow = pd.DataFrame(
        {
            "2026": [250],
        },
        index=["Operating Cash Flow"]
    )

    mock_ticker = type(
        "MockTicker",
        (),
        {
            "income_stmt": income,
            "balance_sheet": balance,
            "cashflow": cashflow,
            "info": {
                "longName": "Test Company",
                "currency": "INR",
                "dividendRate": 10,
                "dividendYield": 0.02,
                "currentPrice": 500
            }
        }
    )()

    with patch(
        "app.data.collectors.financial_collector.yf.Ticker",
        return_value=mock_ticker
    ):
        result = fetch_financial_data("TEST.NS")

    assert result["revenue"] == [1000.0]
    assert result["net_profit"] == [200.0]
    assert result["total_debt"] == 500.0
    assert result["total_equity"] == 1000.0
    assert result["dividend_yield_percent"] == 2.0


def test_empty_symbol():
    with pytest.raises(ValueError):
        fetch_financial_data("")
