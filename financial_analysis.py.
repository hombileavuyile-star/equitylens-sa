
import pandas as pd


def calculate_ratios(data):
    """
    Calculate key financial ratios for a company.
    """

    revenue = data["revenue"]
    net_income = data["net_income"]
    total_assets = data["total_assets"]
    equity = data["equity"]
    total_debt = data["total_debt"]
    current_assets = data["current_assets"]
    current_liabilities = data["current_liabilities"]

    ratios = {
        "ROE (%)": (net_income / equity) * 100,
        "ROA (%)": (net_income / total_assets) * 100,
        "Net Profit Margin (%)": (net_income / revenue) * 100,
        "Debt-to-Equity": total_debt / equity,
        "Current Ratio": current_assets / current_liabilities
    }

    return pd.Series(ratios)


if __name__ == "__main__":
    sample_company = {
        "revenue": 1000000,
        "net_income": 150000,
        "total_assets": 2000000,
        "equity": 1000000,
        "total_debt": 500000,
        "current_assets": 600000,
        "current_liabilities": 300000
    }

    print(calculate_ratios(sample_company))
