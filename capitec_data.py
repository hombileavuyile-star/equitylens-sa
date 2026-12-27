import pandas as pd

CAPITEC_DATA = {
    "company": "Capitec Bank Holdings Limited",
    "ticker": "CPI",
    "exchange": "Johannesburg Stock Exchange",
    "currency": "ZAR",
    "reporting_period": "Six months ended 31 August 2026",
    "source": (
        "https://www.capitecbank.co.za/financial-results/2027/"
    ),
    "financials": {
        "Headline earnings (Rbn)": 9.531,
        "Net interest income (Rbn)": 12.728,
        "Credit impairments (Rbn)": 5.749,
        "Net interest income after impairments (Rbn)": 6.979,
        "Total assets (Rbn)": 271.626,
        "Total liabilities (Rbn)": 209.161,
        "Total equity (Rbn)": 62.465,
        "Net loans and advances (Rbn)": 109.280,
        "Deposits and wholesale funding (Rbn)": 198.069,
        "Return on equity (%)": 31.0,
        "Capital adequacy ratio (%)": 34.0,
        "Cost-to-income ratio (%)": 36.0,
        "Credit loss ratio (%)": 8.4,
    }
}


def get_capitec_data():
    return pd.DataFrame(
        list(CAPITEC_DATA["financials"].items()),
        columns=["Indicator", "Value"]
    )
