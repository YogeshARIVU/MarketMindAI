
from app.agents.base_agent import BaseAgent
from app.agents.contracts import AgentResult, ResearchInput
from app.analysis.growth.growth_classifier import classify_growth


class GrowthAgent(BaseAgent):

    def analyze(self, data: ResearchInput) -> AgentResult:

        if not data.fundamentals:
            return AgentResult(
                agent_name="GrowthAgent",
                status="insufficient_data",
                summary="Financial data is required to classify company growth.",
                warnings=["Revenue and profit growth figures are unavailable."],
            )

        try:
            growth_data = {
                "revenue_growth_percent": data.fundamentals.get(
                    "revenue_growth_percent"
                ),
                "profit_growth_percent": data.fundamentals.get(
                    "profit_growth_percent"
                ),
            }

            result = classify_growth(growth_data)

            # The classifier's actual output key is growth_stage.
            stage = result.get("growth_stage", "UNKNOWN")
            description = result.get("description", "")

            if stage == "INSUFFICIENT_DATA":
                return AgentResult(
                    agent_name="GrowthAgent",
                    status="insufficient_data",
                    summary=description or "More financial data is required.",
                    metrics=result,
                    warnings=[
                        "At least two comparable financial periods are required."
                    ],
                )

            return AgentResult(
                agent_name="GrowthAgent",
                summary=f"Company growth stage: {stage}. {description}",
                metrics=result,
                findings=[
                    f"Growth stage: {stage}",
                    description,
                ],
            )

        except (ValueError, TypeError, KeyError) as error:
            return AgentResult(
                agent_name="GrowthAgent",
                status="failed",
                summary="Growth classification failed.",
                warnings=[str(error)],
            )
