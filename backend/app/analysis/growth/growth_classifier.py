
from typing import Any


def classify_growth(data: dict[str, Any]) -> dict[str, Any]:
    """
    Classify company growth using revenue and profit growth percentages.

    Growth values are percentages, not decimal ratios.
    """

    revenue_growth = data.get("revenue_growth_percent")
    profit_growth = data.get("profit_growth_percent")

    if revenue_growth is None or profit_growth is None:
        return {
            "growth_stage": "INSUFFICIENT_DATA",
            "description": "Revenue and profit growth data are required.",
            "revenue_growth_percent": revenue_growth,
            "profit_growth_percent": profit_growth,
        }

    if revenue_growth >= 20 and profit_growth >= 20:
        stage = "HIGH_GROWTH"
        description = "Strong revenue and profit growth."

    elif revenue_growth >= 10 and profit_growth >= 10:
        stage = "MEDIUM_TO_HIGH"
        description = "Healthy revenue and profit growth."

    elif revenue_growth > 0 and profit_growth > 0:
        stage = "LOW_TO_MEDIUM"
        description = "Positive but moderate growth."

    elif revenue_growth > 0 and profit_growth < 0:
        stage = "REVENUE_GROWTH_PROFIT_DECLINE"
        description = "Revenue is increasing while profit is declining."

    elif revenue_growth < 0 and profit_growth > 0:
        stage = "RECOVERY"
        description = "Profit is improving despite declining revenue."

    elif revenue_growth < 0 and profit_growth < 0:
        stage = "DECLINING"
        description = "Both revenue and profit are declining."

    else:
        stage = "STABLE_OR_MIXED"
        description = "Growth indicators show mixed or limited movement."

    return {
        "growth_stage": stage,
        "description": description,
        "revenue_growth_percent": revenue_growth,
        "profit_growth_percent": profit_growth,
    }
