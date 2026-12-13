
from app.agents.base_agent import BaseAgent
from app.agents.contracts import AgentResult, ResearchInput


class ResearchAgent(BaseAgent):

    def analyze(self, data: ResearchInput) -> AgentResult:
        results = data.agent_results

        findings = []
        warnings = []
        agent_summaries = {}
        bullish_signals = []
        bearish_signals = []

        # Check available source data.
        if data.fundamentals:
            findings.append("Company financial information is available.")
        else:
            warnings.append("Company financial information is missing.")

        if data.price_history:
            findings.append("Historical price information is available.")
        else:
            warnings.append("Historical price information is missing.")

        if data.news:
            findings.append(
                f"{len(data.news)} news articles are available for review."
            )
        else:
            warnings.append("Company news is unavailable.")

        if data.rbi_context:
            repo_rate = data.rbi_context.get("repo_rate_percent")

            if repo_rate is not None:
                findings.append(
                    f"RBI repo rate provided: {repo_rate}%."
                )
            else:
                warnings.append(
                    "RBI repo rate is not verified."
                )
        else:
            warnings.append("RBI policy context is unavailable.")

        # Combine specialist agent results when available.
        for result in results:
            name = result.get("agent_name", "UnknownAgent")
            status = result.get("status", "unknown")
            summary = result.get("summary", "")
            metrics = result.get("metrics", {})
            agent_findings = result.get("findings", [])
            agent_warnings = result.get("warnings", [])

            agent_summaries[name] = {
                "status": status,
                "summary": summary,
                "metrics": metrics,
                "findings": agent_findings,
                "warnings": agent_warnings,
            }

            findings.extend(
                f"{name}: {item}" for item in agent_findings
            )

            warnings.extend(
                f"{name}: {item}" for item in agent_warnings
            )

            if status == "failed":
                warnings.append(f"{name} analysis failed.")

            for key in (
                "signal",
                "trend",
                "market_trend",
                "overall_sentiment",
                "recommendation",
            ):
                value = metrics.get(key)

                if not isinstance(value, str):
                    continue

                normalized = value.strip().upper()

                if normalized in {
                    "BULLISH", "POSITIVE", "UPTREND", "BUY"
                }:
                    bullish_signals.append(
                        f"{name}: {key}={normalized}"
                    )

                elif normalized in {
                    "BEARISH", "NEGATIVE", "DOWNTREND", "SELL"
                }:
                    bearish_signals.append(
                        f"{name}: {key}={normalized}"
                    )

        # Determine research outlook.
        if bullish_signals and not bearish_signals:
            outlook = "BULLISH"
        elif bearish_signals and not bullish_signals:
            outlook = "BEARISH"
        elif bullish_signals and bearish_signals:
            outlook = "MIXED"
        elif not findings and not results:
            outlook = "INSUFFICIENT_DATA"
        else:
            outlook = "NEUTRAL"

        metrics = {
            "symbol": data.symbol,
            "company_name": data.company_name,
            "current_price": data.current_price,
            "price_observations": len(data.price_history),
            "news_articles": len(data.news),
            "total_agents_received": len(results),
            "bullish_signal_count": len(bullish_signals),
            "bearish_signal_count": len(bearish_signals),
            "research_outlook": outlook,
            "bullish_signals": bullish_signals,
            "bearish_signals": bearish_signals,
            "agent_summaries": agent_summaries,
        }

        return AgentResult(
            agent_name="ResearchAgent",
            status="success" if findings or results else "insufficient_data",
            summary=(
                f"Research overview prepared for "
                f"{data.company_name or data.symbol}. "
                f"Overall outlook: {outlook}."
            ),
            metrics=metrics,
            findings=findings,
            warnings=warnings,
        )
