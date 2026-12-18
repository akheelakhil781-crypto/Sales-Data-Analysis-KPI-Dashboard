from pathlib import Path
import pandas as pd


REQUIRED_COLUMNS = {
    "Order ID", "Order Date", "Ship Date", "Customer ID", "Segment",
    "Country", "Region", "Category", "Sub-Category", "Product Name",
    "Sales", "Quantity", "Discount", "Profit",
}


def load_csv(path: str | Path) -> pd.DataFrame:
    """Load a CSV and validate required Superstore columns."""
    csv_path = Path(path)
    if not csv_path.exists():
        raise FileNotFoundError(
            f"Dataset not found: {csv_path}. Download Sample Superstore CSV manually "
            "and place it at data/raw/Sample - Superstore.csv."
        )
    frame = pd.read_csv(csv_path, encoding="utf-8-sig")
    missing = sorted(REQUIRED_COLUMNS.difference(frame.columns))
    if missing:
        raise ValueError(f"Dataset is missing required columns: {', '.join(missing)}")
    return frame


def inspect_dataset(frame: pd.DataFrame) -> dict:
    return {
        "rows": int(frame.shape[0]),
        "columns": int(frame.shape[1]),
        "missing_values": int(frame.isna().sum().sum()),
        "duplicate_rows": int(frame.duplicated().sum()),
    }
