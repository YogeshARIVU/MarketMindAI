
from typing import Any


def calculate_growth(current: float | None, previous: float | None) -> float | None:
    if current is None or previous is None or previous == 0:
        return None

    return round(((current - previous) / abs(previous)) * 100, 2)


def calculate_fundamental_metrics(data: dict[str, Any]) -> dict[str, Any]:
    """
    Calculate basic company fundamental metrics.

    Expected input:
    {
        "revenue": [current_year, previous_year],
        "net_profit": [current_year, previous_year],
        "total_debt": 1000,
        "total_equity": 2000,
        "dividend_per_share": 10,
        "share_price": 1500,
        "operating_profit": 500,
        "total_assets": 5000
    }
    """

    revenue = data.get("revenue", [])
    profit = data.get("net_profit", [])

    revenue_growth = (
        calculate_growth(revenue[0], revenue[1])
        if len(revenue) >= 2 else None
    )

    profit_growth = (
        calculate_growth(profit[0], profit[1])
        if len(profit) >= 2 else None
    )

    debt = data.get("total_debt")
    equity = data.get("total_equity")

    debt_to_equity = (
        round(debt / equity, 2)
        if debt is not None and equity is not None and equity > 0
        else None
    )

    dividend = data.get("dividend_per_share")
    share_price = data.get("share_price")

    dividend_yield = (
        round((dividend / share_price) * 100, 2)
        if dividend is not None and share_price is not None
        and share_price > 0
        else None
    )

    operating_profit = data.get("operating_profit")
    current_revenue = revenue[0] if revenue else None

    operating_margin = (
        round((operating_profit / current_revenue) * 100, 2)
        if operating_profit is not None and current_revenue
        and current_revenue > 0
        else None
    )

    return {
        "revenue_growth_percent": revenue_growth,
        "net_profit_growth_percent": profit_growth,
        "debt_to_equity": debt_to_equity,
        "dividend_yield_percent": dividend_yield,
        "operating_margin_percent": operating_margin,
    }
