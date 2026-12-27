
import pandas as pd
import numpy as np


def analyse_portfolio(prices, weights):
    """
    Calculate portfolio returns and risk.
    prices: DataFrame of historical asset prices.
    weights: Dictionary of asset names and portfolio weights.
    """

    returns = prices.pct_change().dropna()

    weight_series = pd.Series(weights, dtype=float)

    if not np.isclose(weight_series.sum(), 1.0):
        raise ValueError("Portfolio weights must sum to 1.")

    if (weight_series < 0).any():
        raise ValueError("Weights cannot be negative.")

    if set(weight_series.index) != set(returns.columns):
        raise ValueError("Weights must match the price columns.")

    portfolio_returns = returns.dot(weight_series)

    annual_return = (
        (1 + portfolio_returns).prod() **
        (252 / len(portfolio_returns)) - 1
    )

    annual_volatility = portfolio_returns.std() * np.sqrt(252)

    sharpe_ratio = (
        annual_return / annual_volatility
        if annual_volatility != 0 else np.nan
    )

    return {
        "Annualised Return (%)": annual_return * 100,
        "Annualised Volatility (%)": annual_volatility * 100,
        "Sharpe Ratio": sharpe_ratio,
        "Portfolio Returns": portfolio_returns
    }
