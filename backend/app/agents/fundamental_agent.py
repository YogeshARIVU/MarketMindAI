from app.agents.base_agent import BaseAgent
from app.agents.contracts import AgentResult, ResearchInput
from app.analysis.fundamental.financial_metrics import (
    calculate_fundamental_metrics,
)


class FundamentalAgent(BaseAgent):

    def analyze(self, data: ResearchInput) -> AgentResult:
        if not data.fundamentals:
            return AgentResult(
                agent_name="FundamentalAgent",
                status="insufficient_data",
                summary="Company financial data is unavailable.",
                warnings=["Fundamental analysis requires financial statements."],
            )

        try:
            metrics = calculate_fundamental_metrics(data.fundamentals)
            findings = []

            metric_labels = {
                "revenue_growth_percent": "Revenue growth",
                "profit_growth_percent": "Net profit growth",
                "debt_to_equity": "Debt-to-equity ratio",
                "debt_to_equity_ratio": "Debt-to-equity ratio",
                "dividend_yield_percent": "Dividend yield",
                "operating_margin_percent": "Operating profit margin",
                "operating_margin": "Operating profit margin",
            }

            for key, label in metric_labels.items():
                value = metrics.get(key)
                if value is not None:
                    findings.append(f"{label}: {value}")

            if not findings:
                findings.append(
                    "Financial data was received, but no usable metrics were calculated."
                )

            return AgentResult(
                agent_name="FundamentalAgent",
                summary="Fundamental financial analysis completed.",
                metrics=metrics,
                findings=findings,
                warnings=[] if findings else ["No financial metrics available."],
            )

        except (ValueError, TypeError, KeyError, ZeroDivisionError) as error:
            return AgentResult(
                agent_name="FundamentalAgent",
                status="failed",
                summary="Fundamental analysis could not be completed.",
                warnings=[str(error)],
            )