
from pydantic import BaseModel, Field


class ResearchRequest(BaseModel):
    symbol: str = Field(
        ...,
        min_length=1,
        max_length=30,
        examples=["RELIANCE.NS"],
    )


class ResearchResponse(BaseModel):
    symbol: str
    company_name: str | None = None
    total_agents: int
    successful_agents: int
    insufficient_data_agents: int
    failed_agents: int
    research_outlook: str
    agent_results: list[dict] = Field(default_factory=list)
    data_source: dict = Field(default_factory=dict)
    warnings: list[str] = Field(default_factory=list)
