
import pandas as pd

from app.agents.base_agent import BaseAgent
from app.agents.contracts import AgentResult, ResearchInput
from app.analysis.technical.indicators import (
    calculate_indicators,
    get_latest_indicators,
)


class TechnicalAgent(BaseAgent):

    def analyze(self, data: ResearchInput) -> AgentResult:

        if not data.price_history:
            return AgentResult(
                agent_name="TechnicalAgent",
                status="insufficient_data",
                summary="No historical price data available.",
                warnings=["Stock price history is missing."]
            )

        try:
            price_df = pd.DataFrame(data.price_history)

            if "Date" in price_df.columns:
                price_df = price_df.set_index("Date")

            indicators_df = calculate_indicators(price_df)
            metrics = get_latest_indicators(indicators_df)

            findings = []

            rsi = metrics.get("rsi_14")
            trend = metrics.get("trend")

            if rsi is not None:
                if rsi >= 70:
                    findings.append("RSI indicates potentially overbought conditions.")
                elif rsi <= 30:
                    findings.append("RSI indicates potentially oversold conditions.")
                else:
                    findings.append("RSI is within the conventional neutral range.")

            if trend:
                findings.append(f"Current technical trend: {trend}")

            return AgentResult(
                agent_name="TechnicalAgent",
                summary="Technical indicator analysis completed.",
                metrics=metrics,
                findings=findings
            )

        except (ValueError, KeyError, TypeError) as error:
            return AgentResult(
                agent_name="TechnicalAgent",
                status="failed",
                summary="Technical analysis could not be completed.",
                warnings=[str(error)]
            )
