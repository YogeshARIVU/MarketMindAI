
from app.agents.contracts import AgentResult, ResearchInput

from app.agents.technical_agent import TechnicalAgent
from app.agents.fundamental_agent import FundamentalAgent
from app.agents.growth_agent import GrowthAgent
from app.agents.market_agent import MarketAgent
from app.agents.news_agent import NewsAgent
from app.agents.report_agent import ReportAgent
from app.agents.research_agent import ResearchAgent
from app.agents.risk_agent import RiskAgent
from app.agents.sentiment_agent import SentimentAgent


class ResearchOrchestrator:

    def __init__(self, agents=None):
        self.agents = agents if agents is not None else [
            TechnicalAgent(),
            FundamentalAgent(),
            GrowthAgent(),
            MarketAgent(),
            NewsAgent(),
            RiskAgent(),
            SentimentAgent(),
            ResearchAgent(),
            ReportAgent(),
        ]

    def run(self, data: ResearchInput) -> dict:
        results = []

        research_agent = None
        report_agent = None
        analysis_agents = []

        for agent in self.agents:
            if isinstance(agent, ResearchAgent):
                research_agent = agent

            elif isinstance(agent, ReportAgent):
                report_agent = agent

            else:
                analysis_agents.append(agent)

        def execute(agent, research_input):
            try:
                result = agent.analyze(research_input)
                return result.model_dump()

            except Exception as error:
                return AgentResult(
                    agent_name=agent.__class__.__name__,
                    status="failed",
                    summary="Agent analysis failed.",
                    warnings=[str(error)],
                ).model_dump()

        # Execute seven specialist agents.
        for agent in analysis_agents:
            results.append(execute(agent, data))

        # Execute research synthesis.
        if research_agent:
            research_input = data.model_copy(
                update={"agent_results": results}
            )

            research_result = execute(
                research_agent,
                research_input
            )

            results.append(research_result)

        # Generate integrated report.
        if report_agent:
            report_input = data.model_copy(
                update={"agent_results": results}
            )

            report_result = execute(
                report_agent,
                report_input
            )

            results.append(report_result)

        return {
            "symbol": data.symbol,
            "company_name": data.company_name,
            "total_agents": len(self.agents),
            "successful_agents": sum(
                item["status"] == "success" for item in results
            ),
            "insufficient_data_agents": sum(
                item["status"] == "insufficient_data"
                for item in results
            ),
            "failed_agents": sum(
                item["status"] == "failed"
                for item in results
            ),
            "research_outlook": next(
                (
                    item.get("metrics", {}).get("research_outlook")
                    for item in results
                    if item.get("agent_name") == "ResearchAgent"
                ),
                "NOT_AVAILABLE",
            ),
            "agent_results": results,
        }
