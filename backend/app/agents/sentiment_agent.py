
from app.agents.base_agent import BaseAgent
from app.agents.contracts import AgentResult, ResearchInput
from app.analysis.sentiment.sentiment_analyzer import (
    analyze_news_sentiment,
)


class SentimentAgent(BaseAgent):

    def analyze(self, data: ResearchInput) -> AgentResult:

        if not data.news:
            return AgentResult(
                agent_name="SentimentAgent",
                status="insufficient_data",
                summary="News sentiment cannot be evaluated without articles.",
                warnings=["No news articles were supplied."],
            )

        try:
            result = analyze_news_sentiment(data.news)

            if result["overall_sentiment"] == "INSUFFICIENT_DATA":
                return AgentResult(
                    agent_name="SentimentAgent",
                    status="insufficient_data",
                    summary="Insufficient data for sentiment analysis.",
                    metrics=result,
                    warnings=["No usable news articles were found."],
                )

            sentiment = result["overall_sentiment"]

            findings = [
                f"Overall sentiment: {sentiment}",
                f"Overall sentiment score: {result['overall_score']}",
                f"Positive articles: {result['positive_articles']}",
                f"Negative articles: {result['negative_articles']}",
                f"Neutral articles: {result['neutral_articles']}",
            ]

            return AgentResult(
                agent_name="SentimentAgent",
                summary=f"News sentiment classification: {sentiment}.",
                metrics=result,
                findings=findings,
                warnings=[
                    "Lexicon-based sentiment is an initial estimate, "
                    "not a verified market-impact assessment."
                ],
            )

        except (ValueError, TypeError, KeyError) as error:
            return AgentResult(
                agent_name="SentimentAgent",
                status="failed",
                summary="Sentiment analysis could not be completed.",
                warnings=[str(error)],
            )
