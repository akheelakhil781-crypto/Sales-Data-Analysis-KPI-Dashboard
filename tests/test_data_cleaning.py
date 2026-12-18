import pandas as pd

from src.data_cleaning import clean_data
from src.data_loader import load_csv


def sample_frame():
    return pd.DataFrame({
        "Order ID": ["A", "A", "B"],
        "Order Date": ["2024-01-01", "2024-01-01", "not-a-date"],
        "Ship Date": ["2024-01-03", "2024-01-03", "2024-01-05"],
        "Customer ID": ["C1", "C1", "C2"],
        "Segment": ["Consumer", "Consumer", None],
        "Country": ["United States"] * 3,
        "Region": ["East", "East", "West"],
        "Category": ["Furniture", "Furniture", "Technology"],
        "Sub-Category": ["Tables", "Tables", "Phones"],
        "Product Name": ["Table", "Table", "Phone"],
        "Sales": [100, 100, None],
        "Quantity": [1, 1, 2],
        "Discount": [0.1, 0.1, 0.0],
        "Profit": [20, 20, 10],
    })


def test_clean_data_removes_duplicates_and_converts_dates():
    cleaned, summary = clean_data(sample_frame())
    assert summary["duplicates_removed"] == 1
    assert pd.api.types.is_datetime64_any_dtype(cleaned["Order Date"])
    assert cleaned["Month"].dtype == object


def test_missing_sales_row_is_not_silently_counted_as_clean():
    cleaned, _ = clean_data(sample_frame())
    assert "B" not in cleaned["Order ID"].values


def test_load_csv(tmp_path):
    frame = sample_frame()
    path = tmp_path / "sales.csv"
    frame.to_csv(path, index=False)
    loaded = load_csv(path)
    assert len(loaded) == 3
