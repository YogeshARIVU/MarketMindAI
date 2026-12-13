import pandas as pd

from app.agents.base_agent import BaseAgent
from app.agents.contracts import AgentResult, ResearchInput
from app.analysis.risk.risk_analyzer import calculate_risk_metrics


class RiskAgent(BaseAgent):

    def analyze(self, data: ResearchInput) -> AgentResult:
        if not data.price_history:
            return AgentResult(
                agent_name="RiskAgent",
                status="insufficient_data",
                summary="Risk analysis requires historical stock prices.",
                warnings=["Price history is missing."],
            )

        try:
            price_df = pd.DataFrame(data.price_history)

            if "Date" in price_df.columns:
                price_df = price_df.set_index("Date")

            metrics = calculate_risk_metrics(price_df)

            risk_level = metrics.get("risk_level", "UNKNOWN")
            findings = [
                f"Risk classification: {risk_level}",
                f"Maximum drawdown: {metrics.get('maximum_drawdown')}",
                f"Annualized volatility: {metrics.get('annualized_volatility')}",
            ]

            return AgentResult(
                agent_name="RiskAgent",
                summary=f"Historical risk analysis completed: {risk_level} risk.",
                metrics=metrics,
                findings=findings,
            )

        except (ValueError, KeyError, TypeError) as error:
            return AgentResult(
                agent_name="RiskAgent",
                status="failed",
                summary="Risk analysis could not be completed.",
                warnings=[str(error)],
            )