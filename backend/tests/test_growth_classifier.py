
from app.analysis.growth.growth_classifier import classify_growth


def test_high_growth():
    result = classify_growth({
        "revenue_growth_percent": 25,
        "profit_growth_percent": 30,
    })
    assert result["growth_stage"] == "HIGH_GROWTH"


def test_medium_to_high():
    result = classify_growth({
        "revenue_growth_percent": 15,
        "profit_growth_percent": 12,
    })
    assert result["growth_stage"] == "MEDIUM_TO_HIGH"


def test_recovery():
    result = classify_growth({
        "revenue_growth_percent": -5,
        "profit_growth_percent": 10,
    })
    assert result["growth_stage"] == "RECOVERY"


def test_declining():
    result = classify_growth({
        "revenue_growth_percent": -10,
        "profit_growth_percent": -15,
    })
    assert result["growth_stage"] == "DECLINING"


def test_insufficient_data():
    result = classify_growth({
        "revenue_growth_percent": None,
        "profit_growth_percent": 10,
    })
    assert result["growth_stage"] == "INSUFFICIENT_DATA"
