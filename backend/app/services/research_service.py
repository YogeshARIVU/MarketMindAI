
import logging

from app.agents.contracts import ResearchInput
from app.agents.orchestrator import ResearchOrchestrator

from app.data.collectors.rbi_collector import fetch_rbi_context
from app.services.stock_service import get_stock_data
from app.services.news_service import get_company_news

logger = logging.getLogger(__name__)

orchestrator = ResearchOrchestrator()


def run_company_research(symbol: str) -> dict:
    if not symbol or not symbol.strip():
        raise ValueError("Stock symbol cannot be empty.")

    symbol = symbol.strip().upper()
    warnings = []

    # 1. Collect stock prices and financial data
    stock_data = get_stock_data(symbol)

    company_name = stock_data.get("company_name") or symbol

    # 2. Collect company news
    try:
        news_data = get_company_news(company_name)
        news = news_data.get("news", [])
    except Exception as error:
        logger.exception("News collection failed for %s", symbol)
        news = []
        warnings.append(f"News collection failed: {error}")

    # 3. Collect RBI context
    try:
        rbi_context = fetch_rbi_context()
    except Exception as error:
        logger.exception("RBI collection failed")
        rbi_context = {}
        warnings.append(f"RBI collection failed: {error}")

    # 4. Build the shared input for all nine agents
    research_input = ResearchInput(
        symbol=symbol,
        company_name=company_name,
        price_history=stock_data["price_history"],
        current_price=stock_data["current_price"],
        fundamentals=stock_data["fundamentals"],
        news=news,
        rbi_context=rbi_context,
    )

    # 5. Execute the nine-agent pipeline
    result = orchestrator.run(research_input)

    # 6. Return complete research results
    result["data_source"] = {
        "stock": "Yahoo Finance",
        "news": "Google News RSS",
        "rbi": rbi_context.get("source", "RBI"),
    }

    result["warnings"] = warnings

    return result
