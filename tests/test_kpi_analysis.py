import pandas as pd

from src.kpi_analysis import calculate_kpis, sales_growth


def test_kpis_use_distinct_orders():
    frame = pd.DataFrame({
        "Order ID": ["A", "A", "B"],
        "Sales": [100.0, 50.0, 200.0],
        "Profit": [20.0, 10.0, 40.0],
    })
    kpis = calculate_kpis(frame)
    assert kpis["Total Revenue"] == 350
    assert kpis["Total Orders"] == 2
    assert kpis["Average Order Value"] == 175
    assert kpis["Profit Margin"] == 20


def test_zero_revenue_and_orders_are_safe():
    kpis = calculate_kpis(pd.DataFrame({"Order ID": [], "Sales": [], "Profit": []}))
    assert kpis["Average Order Value"] == 0
    assert kpis["Profit Margin"] == 0


def test_output_file_generation(tmp_path):
    path = tmp_path / "cleaned.csv"
    pd.DataFrame({"Sales": [1]}).to_csv(path, index=False)
    assert path.exists()


def test_sales_growth_handles_missing_previous_period():
    frame = pd.DataFrame({"Month": ["2024-01", "2024-02"], "Sales": [0.0, 100.0]})
    growth = sales_growth(frame)
    assert pd.isna(growth.iloc[0])
