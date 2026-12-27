
import streamlit as st
import pandas as pd
import numpy as np
from company_comparison import compare_companies

from financial_analysis import calculate_ratios
from capitec_data import CAPITEC_DATA, get_capitec_data
from valuation import calculate_dcf
from portfolio import analyse_portfolio

st.set_page_config(
    page_title="EquityLens SA",
    page_icon="📈",
    layout="wide"
)

st.title("EquityLens SA")
st.caption("Equity Research | Company Valuation | Portfolio Analytics")

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Select Module",
    [
    "Company Analysis",
    "Company Comparison",
    "Capitec Research",
    "DCF Valuation",
    "Portfolio Analytics",
    "About"
]
)

if page == "Company Analysis":
    st.header("Company Financial Analysis")
    st.write("Enter illustrative company financial information.")

    col1, col2 = st.columns(2)

    with col1:
        revenue = st.number_input("Revenue (R)", min_value=1.0, value=1000000.0)
        net_income = st.number_input("Net Income (R)", min_value=0.0, value=150000.0)
        total_assets = st.number_input("Total Assets (R)", min_value=1.0, value=2000000.0)
        equity = st.number_input("Total Equity (R)", min_value=1.0, value=1000000.0)

    with col2:
        total_debt = st.number_input("Total Debt (R)", min_value=0.0, value=500000.0)
        current_assets = st.number_input("Current Assets (R)", min_value=0.0, value=600000.0)
        current_liabilities = st.number_input("Current Liabilities (R)", min_value=1.0, value=300000.0)

    if st.button("Calculate Financial Ratios"):
        data = {
            "revenue": revenue,
            "net_income": net_income,
            "total_assets": total_assets,
            "equity": equity,
            "total_debt": total_debt,
            "current_assets": current_assets,
            "current_liabilities": current_liabilities
        }

        ratios = calculate_ratios(data)

        st.subheader("Financial Performance")
        st.dataframe(
            ratios.rename("Result"),
            use_container_width=True
        )
elif page == "Company Comparison":
    st.header("Company Financial Comparison")
    st.caption(
        "Compare financial performance across four illustrative companies."
    )

    try:
        comparison = compare_companies()

        selected = st.multiselect(
            "Select companies",
            comparison["company"].tolist(),
            default=comparison["company"].tolist()
        )

        filtered = comparison[
            comparison["company"].isin(selected)
        ]

        st.subheader("Financial Performance")
        st.dataframe(
            filtered.set_index("company"),
            use_container_width=True
        )

        st.subheader("Profitability Comparison")
        chart_data = filtered.set_index("company")[
            ["ROE (%)", "ROA (%)", "Net Profit Margin (%)"]
        ]
        st.bar_chart(chart_data)

        st.subheader("Financial Leverage")
        st.bar_chart(
            filtered.set_index("company")[["Debt-to-Equity"]]
        )

    except Exception as error:
        st.error(f"Unable to load comparison: {error}")
        elif page == "Capitec Research":
    st.header("Capitec Bank Holdings Limited")
    st.caption("JSE: CPI | Banking sector | South Africa")

    st.info(
        "Financial information for the six months ended "
        "31 August 2026. Unaudited interim results."
    )

    financials = CAPITEC_DATA["financials"]

    col1, col2 = st.columns(2)

    with col1:
        st.metric(
            "Headline Earnings",
            f"R{financials['Headline earnings (Rbn)']:.3f}bn"
        )
        st.metric(
            "Return on Equity",
            f"{financials['Return on equity (%)']}%"
        )

    with col2:
        st.metric(
            "Total Assets",
            f"R{financials['Total assets (Rbn)']:.3f}bn"
        )
        st.metric(
            "Capital Adequacy",
            f"{financials['Capital adequacy ratio (%)']}%"
        )

    st.subheader("Financial Performance")
    st.dataframe(
        get_capitec_data(),
        use_container_width=True,
        hide_index=True
    )

    st.subheader("Research Source")
    st.write(
        "Source: Capitec official interim financial results."
    )
    st.link_button(
        "View Official Financial Results",
        CAPITEC_DATA["source"]
    )

    st.caption(
        "All financial figures are reported in South African rand. "
        "Interim figures cover six months and should not be "
        "compared directly with full-year figures."
    )
elif page == "DCF Valuation":
    st.header("Discounted Cash Flow Valuation")
    st.write("Estimate intrinsic company value using your assumptions.")

    col1, col2 = st.columns(2)

    with col1:
        fcf = st.number_input("Free Cash Flow (R)", min_value=1.0, value=1000000.0)
        growth = st.number_input("Annual Growth Rate (%)", 0.0, 99.0, 8.0)
        discount = st.number_input("Discount Rate (%)", 0.1, 99.0, 12.0)

    with col2:
        terminal = st.number_input("Terminal Growth Rate (%)", 0.0, 98.0, 3.0)
        years = st.number_input("Forecast Years", 1, 10, 5)
        shares = st.number_input("Shares Outstanding", min_value=1.0, value=1000000.0)
        net_debt = st.number_input("Net Debt (R)", value=500000.0)

    if st.button("Calculate Intrinsic Value"):
        try:
            result = calculate_dcf(
                fcf,
                growth / 100,
                discount / 100,
                terminal / 100,
                int(years),
                shares,
                net_debt
            )

            st.metric(
                "Intrinsic Value Per Share",
                f"R {result['Intrinsic Value Per Share']:,.2f}"
            )

            st.write("Enterprise Value:", f"R {result['Enterprise Value']:,.2f}")
            st.write("Equity Value:", f"R {result['Equity Value']:,.2f}")

        except ValueError as error:
            st.error(str(error))

elif page == "Portfolio Analytics":
    st.header("Portfolio Risk & Return Analysis")

    st.info("Illustrative portfolio data, not live market prices.")

    prices = pd.DataFrame({
        "Asset A": [100, 102, 101, 105, 108, 110],
        "Asset B": [100, 99, 103, 104, 106, 107],
        "Asset C": [100, 101, 103, 102, 105, 109]
    })

    st.subheader("Asset Allocation")

    a = st.slider("Asset A Weight (%)", 0, 100, 40)
    b = st.slider("Asset B Weight (%)", 0, 100, 30)
    c = 100 - a - b

    if c < 0:
        st.error("Asset A and B weights cannot exceed 100%.")
    else:
        weights = {
            "Asset A": a / 100,
            "Asset B": b / 100,
            "Asset C": c / 100
        }

        st.write("Asset C Weight:", f"{c}%")

        if st.button("Analyse Portfolio"):
            result = analyse_portfolio(prices, weights)

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "Annual Return",
                f"{result['Annualised Return (%)']:.2f}%"
            )

            col2.metric(
                "Annual Volatility",
                f"{result['Annualised Volatility (%)']:.2f}%"
            )

            col3.metric(
                "Sharpe Ratio",
                f"{result['Sharpe Ratio']:.2f}"
            )

            st.line_chart(result["Portfolio Returns"])

elif page == "About":
    st.header("About EquityLens SA")

    st.write("""
    EquityLens SA is a financial analysis platform developed
    to demonstrate practical applications of financial economics,
    investment analysis and Python programming.

    Core capabilities:

    - Financial ratio analysis
    - Discounted cash flow valuation
    - Portfolio risk and return analysis
    - Investment research

    All sample data is illustrative.
    Results are educational estimates and not investment advice.
    """)

    st.write("Developed as an independent finance and data analytics project.")
