
def calculate_dcf(
    free_cash_flow,
    growth_rate,
    discount_rate,
    terminal_growth_rate,
    forecast_years,
    shares_outstanding,
    net_debt
):
    """
    Estimate company intrinsic value using the DCF method.
    """

    if free_cash_flow <= 0:
        raise ValueError("Free cash flow must be positive.")

    if not (0 <= growth_rate < 1):
        raise ValueError("Growth rate must be between 0% and 100%.")

    if not (0 < discount_rate < 1):
        raise ValueError("Discount rate must be between 0% and 100%.")

    if not (0 <= terminal_growth_rate < discount_rate):
        raise ValueError("Terminal growth must be below discount rate.")

    if forecast_years <= 0 or shares_outstanding <= 0:
        raise ValueError("Forecast years and shares must be positive.")

    present_value = 0

    for year in range(1, forecast_years + 1):
        future_fcf = free_cash_flow * (1 + growth_rate) ** year
        present_value += future_fcf / (1 + discount_rate) ** year

    terminal_fcf = (
        free_cash_flow * (1 + growth_rate) ** forecast_years
    ) * (1 + terminal_growth_rate)

    terminal_value = terminal_fcf / (
        discount_rate - terminal_growth_rate
    )

    discounted_terminal_value = terminal_value / (
        1 + discount_rate
    ) ** forecast_years

    enterprise_value = present_value + discounted_terminal_value
    equity_value = enterprise_value - net_debt

    intrinsic_value_per_share = equity_value / shares_outstanding

    return {
        "Enterprise Value": enterprise_value,
        "Equity Value": equity_value,
        "Intrinsic Value Per Share": intrinsic_value_per_share
    }
