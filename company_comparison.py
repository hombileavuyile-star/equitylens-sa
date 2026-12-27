
import pandas as pd


def compare_companies(file_path="data/sample_financial_data.csv"):
    """
    Compare companies using key financial performance indicators.
    """

    df = pd.read_csv(file_path)

    required_columns = [
        "company", "sector", "revenue", "net_income",
        "total_assets", "equity", "total_debt",
        "current_assets", "current_liabilities"
    ]

    missing = set(required_columns) - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    if (df[["revenue", "total_assets", "equity",
            "current_liabilities"]] <= 0).any().any():
        raise ValueError("Financial denominators must be positive.")

    df["ROE (%)"] = df["net_income"] / df["equity"] * 100

    df["ROA (%)"] = (
        df["net_income"] / df["total_assets"] * 100
    )

    df["Net Profit Margin (%)"] = (
        df["net_income"] / df["revenue"] * 100
    )

    df["Debt-to-Equity"] = (
        df["total_debt"] / df["equity"]
    )

    df["Current Ratio"] = (
        df["current_assets"] / df["current_liabilities"]
    )

    return df[
        [
            "company",
            "sector",
            "ROE (%)",
            "ROA (%)",
            "Net Profit Margin (%)",
            "Debt-to-Equity",
            "Current Ratio"
        ]
    ]


if __name__ == "__main__":
    results = compare_companies()
    print(results.round(2))
