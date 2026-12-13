
import numpy as np
import pandas as pd

from app.analysis.risk.risk_analyzer import calculate_risk_metrics


def test_risk_metrics():
    dates = pd.date_range(
        start="2025-01-01",
        periods=100,
        freq="B"
    )

    prices = np.linspace(100, 150, 100)

    data = pd.DataFrame(
        {"Close": prices},
        index=dates
    )

    result = calculate_risk_metrics(data)

    assert result["annualized_volatility"] >= 0
    assert result["maximum_drawdown"] <= 0
    assert result["risk_level"] in ["LOW", "MODERATE", "HIGH"]
    assert result["observations"] == 99


def test_invalid_price_data():
    data = pd.DataFrame({"Close": [100, -10, 120]})

    try:
        calculate_risk_metrics(data)
        assert False, "Expected ValueError"
    except ValueError:
        assert True
