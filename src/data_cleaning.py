from pathlib import Path
import numpy as np
import pandas as pd


DATE_COLUMNS = ("Order Date", "Ship Date")
NUMERIC_COLUMNS = ("Sales", "Quantity", "Discount", "Profit")


def clean_data(frame: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Clean a copy of the data without deleting important records silently."""
    cleaned = frame.copy()
    initial_rows = len(cleaned)
    duplicate_count = int(cleaned.duplicated().sum())
    cleaned = cleaned.drop_duplicates()

    missing_before = cleaned.isna().sum()
    for column in DATE_COLUMNS:
        cleaned[column] = pd.to_datetime(cleaned[column], errors="coerce")
    for column in NUMERIC_COLUMNS:
        cleaned[column] = pd.to_numeric(cleaned[column], errors="coerce")

    # Invalid numeric values are retained as missing and reported; important records are not dropped.
    cleaned.loc[cleaned["Sales"] < 0, "Sales"] = np.nan
    cleaned.loc[cleaned["Quantity"] <= 0, "Quantity"] = np.nan
    cleaned.loc[(cleaned["Discount"] < 0) | (cleaned["Discount"] > 1), "Discount"] = np.nan

    # Text fields with missing values are labelled only for dimensions; no important row is deleted.
    for column in ("Region", "Category", "Sub-Category", "Segment", "Country"):
        if column in cleaned.columns:
            cleaned[column] = cleaned[column].fillna("Unknown")

    missing_after = cleaned.isna().sum()
    cleaned = cleaned.dropna(subset=["Order ID", "Order Date", "Sales", "Profit"])
    summary = {
        "initial_rows": initial_rows,
        "duplicates_removed": duplicate_count,
        "rows_removed_for_required_missing_values": initial_rows - duplicate_count - len(cleaned),
        "missing_before": missing_before[missing_before.gt(0)].to_dict(),
        "missing_after_cleaning": missing_after[missing_after.gt(0)].to_dict(),
    }
    cleaned = cleaned.reset_index(drop=True)
    cleaned["Year"] = cleaned["Order Date"].dt.year
    cleaned["Month"] = cleaned["Order Date"].dt.to_period("M").astype(str)
    cleaned["Profit Margin"] = cleaned["Profit"] / cleaned["Sales"].replace(0, pd.NA) * 100
    return cleaned, summary


def save_processed(frame: pd.DataFrame, path: str | Path) -> Path:
    output = Path(path)
    output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(output, index=False)
    return output
