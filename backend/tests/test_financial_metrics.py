
from app.analysis.fundamental.financial_metrics import (
    calculate_fundamental_metrics,
)


def test_fundamental_metrics():
    data = {
        "revenue": [1200, 1000],
        "net_profit": [240, 200],
        "total_debt": 1000,
        "total_equity": 2000,
        "dividend_per_share": 10,
        "share_price": 1000,
        "operating_profit": 300,
    }

    result = calculate_fundamental_metrics(data)

    assert result["revenue_growth_percent"] == 20.0
    assert result["net_profit_growth_percent"] == 20.0
    assert result["debt_to_equity"] == 0.5
    assert result["dividend_yield_percent"] == 1.0
    assert result["operating_margin_percent"] == 25.0

