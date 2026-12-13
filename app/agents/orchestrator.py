from app.agents.contracts import AgentResult, ResearchInput


class ResearchOrchestrator:
    def __init__(self, agents=None):
        self.agents = agents or []

    def run(self, data: ResearchInput) -> dict:
        results = []

        for agent in self.agents:
            try:
                result = agent.analyze(data)
                results.append(result.model_dump())

            except Exception as error:
                results.append(
                    AgentResult(
                        agent_name=agent.__class__.__name__,
                        status="failed",
                        summary="Agent analysis failed.",
                        warnings=[str(error)],
                    ).model_dump()
                )

        return {
            "symbol": data.symbol,
            "company_name": data.company_name,
            "total_agents": len(self.agents),
            "successful_agents": sum(item["status"] == "success" for item in results),
            "failed_agents": sum(item["status"] == "failed" for item in results),
            "agent_results": results,
        }
