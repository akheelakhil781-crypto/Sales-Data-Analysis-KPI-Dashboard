from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid")


def _save(fig, output: Path) -> None:
    fig.tight_layout()
    fig.savefig(output, dpi=150, bbox_inches="tight")
    plt.close(fig)


def generate_visualizations(frame: pd.DataFrame, output_dir: str | Path) -> list[Path]:
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)
    generated = []

    monthly = frame.groupby("Month", as_index=False)["Sales"].sum().sort_values("Month")
    fig, ax = plt.subplots(figsize=(12, 5))
    sns.lineplot(data=monthly, x="Month", y="Sales", marker="o", ax=ax)
    ax.set(title="Monthly Sales Trend", xlabel="Month", ylabel="Sales (currency)")
    ax.tick_params(axis="x", rotation=45)
    generated.append(output / "monthly_sales_trend.png")
    _save(fig, generated[-1])

    category = frame.groupby("Category", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(data=category, x="Category", y="Sales", hue="Category", legend=False, ax=ax)
    ax.set(title="Category-wise Sales", xlabel="Category", ylabel="Sales (currency)")
    generated.append(output / "category_sales.png")
    _save(fig, generated[-1])

    region = frame.groupby("Region", as_index=False)["Sales"].sum().sort_values("Sales", ascending=False)
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(data=region, x="Region", y="Sales", hue="Region", legend=False, ax=ax)
    ax.set(title="Region-wise Sales", xlabel="Region", ylabel="Sales (currency)")
    generated.append(output / "region_sales.png")
    _save(fig, generated[-1])

    segment = frame.groupby("Segment", as_index=False)["Sales"].sum()
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(data=segment, x="Segment", y="Sales", hue="Segment", legend=False, ax=ax)
    ax.set(title="Sales by Customer Segment", xlabel="Segment", ylabel="Sales (currency)")
    generated.append(output / "segment_sales.png")
    _save(fig, generated[-1])

    top_products = frame.groupby("Product Name", as_index=False)["Sales"].sum().nlargest(10, "Sales")
    fig, ax = plt.subplots(figsize=(12, 7))
    sns.barplot(data=top_products, y="Product Name", x="Sales", hue="Product Name", legend=False, ax=ax)
    ax.set(title="Top 10 Products by Sales", xlabel="Sales (currency)", ylabel="Product")
    generated.append(output / "top_10_products.png")
    _save(fig, generated[-1])

    yearly = frame.groupby("Year", as_index=False)["Sales"].sum()
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(data=yearly, x="Year", y="Sales", hue="Year", legend=False, ax=ax)
    ax.set(title="Yearly Sales", xlabel="Year", ylabel="Sales (currency)")
    generated.append(output / "yearly_sales.png")
    _save(fig, generated[-1])

    category_profit = frame.groupby("Category", as_index=False)["Profit"].sum()
    fig, ax = plt.subplots(figsize=(9, 5))
    sns.barplot(data=category_profit, x="Category", y="Profit", hue="Category", legend=False, ax=ax)
    ax.set(title="Profit by Category", xlabel="Category", ylabel="Profit (currency)")
    generated.append(output / "category_profit.png")
    _save(fig, generated[-1])
    return generated
