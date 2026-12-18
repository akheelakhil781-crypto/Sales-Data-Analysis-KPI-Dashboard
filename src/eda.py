import pandas as pd


def run_eda(frame: pd.DataFrame) -> dict[str, pd.DataFrame]:
    analyses = {
        "category": frame.groupby("Category", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")),
        "region": frame.groupby("Region", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")),
        "segment": frame.groupby("Segment", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")),
        "sub_category": frame.groupby("Sub-Category", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")),
        "monthly": frame.groupby("Month", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")),
        "yearly": frame.groupby("Year", as_index=False).agg(Sales=("Sales", "sum"), Profit=("Profit", "sum")),
        "top_products": frame.groupby("Product Name", as_index=False)["Sales"].sum().nlargest(10, "Sales"),
        "least_profitable_products": frame.groupby("Product Name", as_index=False)["Profit"].sum().nsmallest(10, "Profit"),
    }
    return analyses
