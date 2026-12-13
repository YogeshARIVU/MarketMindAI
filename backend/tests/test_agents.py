import pandas as pd

from app.agents.contracts import ResearchInput
from app.agents.technical_agent import TechnicalAgent
from app.agents.fundamental_agent import FundamentalAgent
from app.agents.growth_agent import GrowthAgent
from app.agents.market_agent import MarketAgent
from app.agents.news_agent import NewsAgent
from app.agents.report_agent import ReportAgent
from app.agents.research_agent import ResearchAgent
from app.agents.risk_agent import RiskAgent
from app.agents.sentiment_agent import SentimentAgent
from app.agents.orchestrator import ResearchOrchestrator


def sample_input():
    dates = pd.bdate_range(end="2026-12-11", periods=250)

    prices = []

    for index, date in enumerate(dates):
        close = 100 + index * 0.5

        prices.append({
            "Date": str(date.date()),
            "Open": close - 0.5,
            "High": close + 1,
            "Low": close - 1,
            "Close": close,
            "Volume": 100000 + index * 100,
        })

    return ResearchInput(
        symbol="RELIANCE.NS",
        company_name="Reliance Industries",
        price_history=prices,
        current_price=224.5,
        fundamentals={
            "revenue": [1200, 1000],
            "net_profit": [240, 200],
            "total_debt": 1000,
            "total_equity": 2000,
            "dividend_per_share": 10,
            "share_price": 1000,
            "operating_profit": 300,
            "revenue_growth_percent": 20,
            "profit_growth_percent": 20,
        },
        news=[
            {
                "title": "Company announces business expansion",
                "summary": "The company reported strong growth.",
                "source": "Example News",
                "published_at": "2026-12-12",
                "url": "https://example.com/news",
            },
            {
                "title": "Company reports higher revenue",
                "summary": "Revenue increased during the period.",
                "source": "Example News",
                "published_at": "2026-12-11",
                "url": "https://example.com/revenue",
            },
        ],
        rbi_context={
            "repo_rate_percent": None,
            "status": "SOURCE_REACHABLE",
        },
    )


def test_technical_agent():
    result = TechnicalAgent().analyze(sample_input())

    assert result.agent_name == "TechnicalAgent"
    assert result.status == "success"
    assert "rsi_14" in result.metrics


def test_fundamental_agent():
    result = FundamentalAgent().analyze(sample_input())

    assert result.agent_name == "FundamentalAgent"
    assert result.status == "success"
    assert result.metrics


def test_growth_agent():
    result = GrowthAgent().analyze(sample_input())

    assert result.agent_name == "GrowthAgent"
    assert result.status == "success"
    assert result.metrics.get("growth_stage") == "HIGH_GROWTH"


def test_market_agent():
    result = MarketAgent().analyze(sample_input())

    assert result.agent_name == "MarketAgent"
    assert result.status == "success"
    assert result.metrics.get("trend") is not None


def test_news_agent():
    result = NewsAgent().analyze(sample_input())

    assert result.agent_name == "NewsAgent"
    assert result.status == "success"
    assert result.metrics["article_count"] == 2
    assert len(result.evidence) == 2


def test_report_agent():
    result = ReportAgent().analyze(sample_input())

    assert result.agent_name == "ReportAgent"
    assert result.status == "success"
    assert result.evidence
    assert "MarketMind AI Research Report" in result.evidence[0]["content"]


def test_research_agent():
    result = ResearchAgent().analyze(sample_input())

    assert result.agent_name == "ResearchAgent"
    assert result.status == "success"
    assert result.metrics["symbol"] == "RELIANCE.NS"


def test_risk_agent():
    result = RiskAgent().analyze(sample_input())

    assert result.agent_name == "RiskAgent"
    assert result.status == "success"
    assert "risk_level" in result.metrics


def test_sentiment_agent():
    result = SentimentAgent().analyze(sample_input())

    assert result.agent_name == "SentimentAgent"
    assert result.status == "success"
    assert result.metrics


def test_orchestrator_runs_all_nine_agents():
    result = ResearchOrchestrator().run(sample_input())

    assert result["total_agents"] == 9
    assert len(result["agent_results"]) == 9
    assert result["successful_agents"] + result["insufficient_data_agents"] + result["failed_agents"] == 9