
import numpy as np
import pandas as pd


def calculate_risk_metrics(data: pd.DataFrame) -> dict:
    """
    Calculate historical stock risk metrics.

    Required column: Close
    """

    if data is None or data.empty:
        raise ValueError("Stock price data cannot be empty.")

    if "Close" not in data.columns:
        raise ValueError("Stock data must contain a Close column.")

    close = pd.to_numeric(data["Close"], errors="coerce").dropna()
    close = close.sort_index()

    if len(close) < 2:
        raise ValueError("At least two valid closing prices are required.")

    if (close <= 0).any():
        raise ValueError("Closing prices must be positive.")

    returns = close.pct_change().dropna()

    # Annualized historical volatility
    volatility = returns.std() * np.sqrt(252)

    # Maximum drawdown
    running_peak = close.cummax()
    drawdowns = (close / running_peak) - 1
    max_drawdown = drawdowns.min()

    # Historical average daily return
    average_daily_return = returns.mean()

    # Annualized Sharpe ratio using zero risk-free rate.
    # This is a simplified historical measure.
    sharpe_ratio = (
        (average_daily_return / returns.std()) * np.sqrt(252)
        if returns.std() != 0
        else None
    )

    # Historical risk classification
    if volatility < 0.15:
        risk_level = "LOW"
    elif volatility < 0.30:
        risk_level = "MODERATE"
    else:
        risk_level = "HIGH"

    return {
        "annualized_volatility": float(volatility),
        "maximum_drawdown": float(max_drawdown),
        "average_daily_return": float(average_daily_return),
        "sharpe_ratio": (
            float(sharpe_ratio)
            if sharpe_ratio is not None
            else None
        ),
        "risk_level": risk_level,
        "observations": int(len(returns)),
    }
