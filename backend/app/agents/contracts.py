
from typing import Any

from pydantic import BaseModel, Field


class ResearchInput(BaseModel):
    symbol: str
    company_name: str | None = None
    price_history: list[dict[str, Any]] = Field(default_factory=list)
    current_price: float | None = None
    fundamentals: dict[str, Any] = Field(default_factory=dict)
    dividends: dict[str, Any] = Field(default_factory=dict)
    news: list[dict[str, Any]] = Field(default_factory=list)
    rbi_context: dict[str, Any] = Field(default_factory=dict)
    agent_results: list[dict[str, Any]] = Field(default_factory=list)


class AgentResult(BaseModel):
    agent_name: str
    status: str = "success"
    summary: str = ""
    metrics: dict[str, Any] = Field(default_factory=dict)
    findings: list[str] = Field(default_factory=list)
    warnings: list[str] = Field(default_factory=list)
    evidence: list[dict[str, Any]] = Field(default_factory=list)
