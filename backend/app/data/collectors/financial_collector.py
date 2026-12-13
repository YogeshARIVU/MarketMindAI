
import logging
from typing import Any

import yfinance as yf

logger = logging.getLogger(__name__)


def fetch_financial_data(symbol: str) -> dict[str, Any]:
    if not symbol or not symbol.strip():
        raise ValueError("Stock symbol cannot be empty.")

    symbol = symbol.strip().upper()

    try:
        ticker = yf.Ticker(symbol)

        income = ticker.income_stmt
        balance = ticker.balance_sheet
        cashflow = ticker.cashflow
        info = ticker.info

        def get_latest_values(statement, row_name):
            if statement is None or statement.empty:
                return []

            if row_name not in statement.index:
                return []

            values = statement.loc[row_name].dropna()

            # Keep the latest two reporting periods
            return [
                float(value)
                for value in values.iloc[:2]
            ]

        revenue = get_latest_values(income, "Total Revenue")
        net_profit = get_latest_values(income, "Net Income")

        operating_profit_values = get_latest_values(
            income, "Operating Income"
        )

        operating_profit = (
            operating_profit_values[0]
            if operating_profit_values else None
        )

        total_debt_values = get_latest_values(
            balance, "Total Debt"
        )

        total_equity_values = get_latest_values(
            balance, "Stockholders Equity"
        )

        cash_flow_values = get_latest_values(
            cashflow, "Operating Cash Flow"
        )

        total_debt = (
            total_debt_values[0] if total_debt_values else None
        )

        total_equity = (
            total_equity_values[0] if total_equity_values else None
        )

        operating_cash_flow = (
            cash_flow_values[0] if cash_flow_values else None
        )

        dividend_per_share = info.get("dividendRate")

        current_price = (
            info.get("currentPrice")
            or info.get("regularMarketPrice")
        )

        dividend_yield = info.get("dividendYield")

        result = {
            "symbol": symbol,
            "company_name": (
                info.get("longName")
                or info.get("shortName")
            ),
            "currency": info.get("currency"),
            "revenue": revenue,
            "net_profit": net_profit,
            "operating_profit": operating_profit,
            "total_debt": total_debt,
            "total_equity": total_equity,
            "operating_cash_flow": operating_cash_flow,
            "dividend_per_share": dividend_per_share,
            "dividend_yield_percent": (
                round(float(dividend_yield) * 100, 2)
                if dividend_yield is not None else None
            ),
            "share_price": current_price,
            "data_source": "Yahoo Finance",
        }

        logger.info(
            "Financial data fetched for %s", symbol
        )

        return result

    except Exception:
        logger.exception(
            "Financial data collection failed for %s", symbol
        )
        raise
