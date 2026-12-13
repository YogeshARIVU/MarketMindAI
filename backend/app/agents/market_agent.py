import pandas as pd

from app.agents.base_agent import BaseAgent
from app.agents.contracts import AgentResult, ResearchInput
from app.analysis.technical.indicators import (
    calculate_indicators,
    get_latest_indicators,
)


class MarketAgent(BaseAgent):

    def analyze(self, data: ResearchInput) -> AgentResult:
        if not data.price_history:
            return AgentResult(
                agent_name="MarketAgent",
                status="insufficient_data",
                summary="Market direction cannot be evaluated without price history.",
                warnings=["Historical stock prices are missing."],
            )

        try:
            price_df = pd.DataFrame(data.price_history)

            if "Date" in price_df.columns:
                price_df = price_df.set_index("Date")

            indicators = calculate_indicators(price_df)
            latest = get_latest_indicators(indicators)

            trend = latest.get("trend")
            macd = latest.get("macd")
            signal = latest.get("macd_signal")
            rsi = latest.get("rsi_14")

            findings = []

            if trend:
                findings.append(f"Price trend classification: {trend}")

            if macd is not None and signal is not None:
                if macd > signal:
                    findings.append("MACD is above its signal line.")
                elif macd < signal:
                    findings.append("MACD is below its signal line.")
                else:
                    findings.append("MACD and signal line are equal.")

            if rsi is not None:
                findings.append(f"Latest RSI: {rsi:.2f}")

            if data.rbi_context:
                repo_rate = data.rbi_context.get("repo_rate_percent")
                if repo_rate is not None:
                    findings.append(f"Reported RBI repo rate: {repo_rate}%")
                else:
                    findings.append(
                        "RBI context is present, but the repo rate is not verified."
                    )

            return AgentResult(
                agent_name="MarketAgent",
                summary=f"Market trend analysis completed: {trend or 'UNCONFIRMED'}.",
                metrics=latest,
                findings=findings,
            )

        except (ValueError, KeyError, TypeError) as error:
            return AgentResult(
                agent_name="MarketAgent",
                status="failed",
                summary="Market analysis could not be completed.",
                warnings=[str(error)],
            )