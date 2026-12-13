
from app.agents.base_agent import BaseAgent
from app.agents.contracts import AgentResult, ResearchInput
from app.services.ollama_service import generate_ai_response


class ReportAgent(BaseAgent):

    def analyze(self, data: ResearchInput) -> AgentResult:
        company = data.company_name or data.symbol

        research = next(
            (
                item for item in data.agent_results
                if item.get("agent_name") == "ResearchAgent"
            ),
            {},
        )

        research_metrics = research.get("metrics", {})
        outlook = research_metrics.get(
            "research_outlook", "NOT_AVAILABLE"
        )

        lines = [
            f"# MarketMind AI Research Report: {company}",
            "",
            f"**Stock Symbol:** {data.symbol}",
            f"**Current Price:** {data.current_price or 'Unavailable'}",
            f"**Research Outlook:** {outlook}",
            "",
            "> This is an automated research classification, not a "
            "personalized investment recommendation.",
            "",
            "## Agent Analysis",
        ]

        agent_summaries = research_metrics.get(
            "agent_summaries", {}
        )

        if agent_summaries:
            for name, result in agent_summaries.items():
                lines.extend([
                    "",
                    f"### {name}",
                    result.get("summary") or "No summary available.",
                ])

                for finding in result.get("findings", []):
                    lines.append(f"- Finding: {finding}")

                for warning in result.get("warnings", []):
                    lines.append(f"- Warning: {warning}")

        else:
            lines.append("- No agent analysis available.")

        lines.extend(["", "## Directional Signals"])

        for signal in research_metrics.get("bullish_signals", []):
            lines.append(f"- Bullish: {signal}")

        for signal in research_metrics.get("bearish_signals", []):
            lines.append(f"- Bearish: {signal}")

        lines.extend(["", "## Financial Information"])

        if data.fundamentals:
            for key, value in data.fundamentals.items():
                lines.append(
                    f"- **{key.replace('_', ' ').title()}:** {value}"
                )
        else:
            lines.append("- Financial information unavailable.")

        lines.extend(["", "## Company News"])

        if data.news:
            for article in data.news[:10]:
                title = article.get("title", "Untitled")
                url = article.get("url")
                published = article.get(
                    "published_at", "Date unavailable"
                )
                source = article.get("source", "Unknown source")

                if url:
                    lines.append(
                        f"- [{title}]({url}) — {source} — {published}"
                    )
                else:
                    lines.append(
                        f"- {title} — {source} — {published}"
                    )
        else:
            lines.append("- No news articles available.")

        lines.extend(["", "## RBI Context"])

        repo_rate = data.rbi_context.get("repo_rate_percent")

        if repo_rate is not None:
            lines.append(f"- RBI repo rate: {repo_rate}%")
        else:
            lines.append("- RBI repo rate has not been verified.")

        lines.append(
            f"- Source status: "
            f"{data.rbi_context.get('status', 'Unavailable')}"
        )

        lines.extend([
            "",
            "## Important Disclaimer",
            "This report is for informational research purposes only. "
            "It is not a guaranteed prediction or personalized investment "
            "advice. Verify financial figures and news with their original "
            "sources before making financial decisions.",
        ])

        # Generate the original research report
        report = "\n".join(lines)

        # Generate AI executive summary using Ollama
        warnings = []
        ai_summary = None

        try:
            ai_summary = generate_ai_response(
                prompt=f"""
Analyze the following company research report.

Company: {company}
Stock Symbol: {data.symbol}
Research Outlook: {outlook}

Research Report:
{report}

Write a professional executive summary covering:

1. Overall company outlook.
2. Financial strengths and weaknesses.
3. Technical and market conditions.
4. Important company news.
5. Major risks.
6. Positive and negative growth indicators.

Rules:
- Use only information present in the report.
- Never invent financial figures or news.
- Clearly identify missing information.
- Explain uncertainty where evidence is limited.
- Do not guarantee stock price movements.
- Do not provide personalized investment advice.
- Use simple, professional language.
""",
                system_prompt=(
                    "You are MarketMind AI, a financial research "
                    "assistant. Provide evidence-based, cautious "
                    "and professional analysis."
                ),
            )

            report += (
                "\n\n## AI Executive Summary\n\n"
                + ai_summary
            )

        except Exception as error:
            warnings.append(
                f"AI summary unavailable: {str(error)}"
            )

        return AgentResult(
            agent_name="ReportAgent",
            summary=(
                f"Integrated research report generated for {company}."
            ),
            metrics={
                "report_length": len(report),
                "research_outlook": outlook,
                "ai_summary_generated": ai_summary is not None,
            },
            findings=[
                "Integrated Markdown research report generated.",
                (
                    "Llama 3.2 executive summary generated."
                    if ai_summary
                    else "AI executive summary was unavailable."
                ),
            ],
            warnings=warnings,
            evidence=[
                {
                    "type": "markdown_report",
                    "content": report,
                }
            ],
        )
