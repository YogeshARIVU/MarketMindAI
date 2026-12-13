
import pytest

from app.agents.contracts import ResearchInput, AgentResult
from app.agents.base_agent import BaseAgent


def test_research_input_defaults():
    data = ResearchInput(symbol="RELIANCE.NS")

    assert data.symbol == "RELIANCE.NS"
    assert data.price_history == []
    assert data.news == []


def test_agent_result_creation():
    result = AgentResult(
        agent_name="TechnicalAgent",
        summary="Technical analysis completed",
        metrics={"rsi": 55.0},
        findings=["Price is above SMA 50"]
    )

    assert result.agent_name == "TechnicalAgent"
    assert result.metrics["rsi"] == 55.0


def test_base_agent_requires_analyze():
    with pytest.raises(TypeError):
        BaseAgent()
