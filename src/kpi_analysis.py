import pandas as pd


def calculate_kpis(frame: pd.DataFrame) -> dict:
    revenue = float(frame["Sales"].sum()) if "Sales" in frame else 0.0
    profit = float(frame["Profit"].sum()) if "Profit" in frame else 0.0
    orders = int(frame["Order ID"].nunique()) if "Order ID" in frame else 0
    return {
        "Total Revenue": revenue,
        "Total Profit": profit,
        "Total Orders": orders,
        "Average Order Value": revenue / orders if orders else 0.0,
        "Profit Margin": profit / revenue * 100 if revenue else 0.0,
    }


def sales_growth(frame: pd.DataFrame, period: str = "Month") -> pd.Series:
    period_column = "Month" if period == "Month" else "Year"
    if period_column not in frame.columns:
        return pd.Series(dtype=float)
    totals = frame.groupby(period_column)["Sales"].sum().sort_index()
    return totals.pct_change(fill_method=None).replace([float("inf"), float("-inf")], pd.NA) * 100


def periodic_totals(frame: pd.DataFrame, period: str = "Month") -> pd.DataFrame:
    period_column = "Month" if period == "Month" else "Year"
    return frame.groupby(period_column, as_index=False).agg(
        Sales=("Sales", "sum"), Profit=("Profit", "sum")
    ).sort_values(period_column)
