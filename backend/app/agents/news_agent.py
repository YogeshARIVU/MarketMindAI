from app.agents.base_agent import BaseAgent
from app.agents.contracts import AgentResult, ResearchInput


class NewsAgent(BaseAgent):

    def analyze(self, data: ResearchInput) -> AgentResult:
        if not data.news:
            return AgentResult(
                agent_name="NewsAgent",
                status="insufficient_data",
                summary="No company news articles are available.",
                warnings=["News collection returned no articles."],
            )

        articles = []
        evidence = []
        findings = []

        for article in data.news:
            title = str(article.get("title") or "").strip()

            if not title:
                continue

            source = article.get("source", "Unknown")
            published_at = article.get("published_at")
            url = article.get("url")

            articles.append({
                "title": title,
                "source": source,
                "published_at": published_at,
                "url": url,
            })

            evidence.append({
                "title": title,
                "source": source,
                "published_at": published_at,
                "url": url,
            })

        if not articles:
            return AgentResult(
                agent_name="NewsAgent",
                status="insufficient_data",
                summary="No valid news articles were found.",
                warnings=["Received news entries did not contain usable titles."],
            )

        findings.append(f"Collected {len(articles)} valid news articles.")

        for article in articles[:5]:
            findings.append(f"News: {article['title']}")

        return AgentResult(
            agent_name="NewsAgent",
            summary=f"Collected and organized {len(articles)} company news articles.",
            metrics={"article_count": len(articles)},
            findings=findings,
            evidence=evidence,
        )