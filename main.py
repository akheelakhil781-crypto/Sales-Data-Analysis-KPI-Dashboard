import argparse
from pathlib import Path
import pandas as pd

from src.data_loader import load_csv, inspect_dataset
from src.data_cleaning import clean_data, save_processed
from src.kpi_analysis import calculate_kpis, sales_growth
from src.eda import run_eda
from src.visualizations import generate_visualizations


PROJECT_ROOT = Path(__file__).resolve().parent


def run_pipeline(input_csv: Path) -> dict:
    frame = load_csv(input_csv)
    print("Dataset inspection:", inspect_dataset(frame))
    cleaned, summary = clean_data(frame)
    print("Cleaning summary:", summary)

    processed_path = save_processed(cleaned, PROJECT_ROOT / "data" / "processed" / "cleaned_sales.csv")
    powerbi_path = save_processed(cleaned, PROJECT_ROOT / "data" / "processed" / "powerbi_sales.csv")
    kpis = calculate_kpis(cleaned)
    print("KPIs:")
    for name, value in kpis.items():
        print(f"  {name}: {value:,.2f}")
    reports = PROJECT_ROOT / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    (reports / "sales_summary.txt").write_text(
        "Sales summary\n"
        f"Total Revenue: {kpis['Total Revenue']:,.2f}\n"
        f"Total Orders: {kpis['Total Orders']:,}\n"
        f"Average Order Value: {kpis['Average Order Value']:,.2f}\n",
        encoding="utf-8",
    )
    (reports / "profit_summary.txt").write_text(
        "Profit summary\n"
        f"Total Profit: {kpis['Total Profit']:,.2f}\n"
        f"Profit Margin: {kpis['Profit Margin']:,.2f}%\n",
        encoding="utf-8",
    )
    growth = sales_growth(cleaned)
    print("Monthly sales growth (%):")
    print(growth.to_string())

    analyses = run_eda(cleaned)
    for name, table in analyses.items():
        table.to_csv(reports / f"{name}_analysis.csv", index=False)
    charts = generate_visualizations(cleaned, reports)
    print(f"Saved processed data: {processed_path}")
    print(f"Saved Power BI CSV: {powerbi_path}")
    print(f"Generated {len(charts)} charts in {reports}")
    return {"kpis": kpis, "growth": growth, "processed_path": processed_path}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Sales Data Analysis pipeline")
    parser.add_argument(
        "--input",
        type=Path,
        default=PROJECT_ROOT / "data" / "raw" / "Sample - Superstore.csv",
        help="Real Superstore CSV; if absent, use --demo.",
    )
    parser.add_argument("--demo", action="store_true", help="Use clearly labelled demo data.")
    args = parser.parse_args()
    input_path = PROJECT_ROOT / "data" / "raw" / "demo_superstore.csv" if args.demo else args.input
    if not args.demo and not input_path.exists():
        raise SystemExit(
            f"Dataset not found: {input_path}\n"
            "Download the Superstore CSV manually from Kaggle and place it at "
            "data/raw/Sample - Superstore.csv, or run with --demo."
        )
    run_pipeline(input_path)
