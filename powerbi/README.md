# Power BI implementation guide

No `.pbix` is included or claimed. Power BI Desktop must be used to create and save it.

## Data
1. Run `python main.py --demo` for demo data or, after adding the real CSV, run `python main.py`.
2. In Power BI Desktop choose **Get data > Text/CSV** and open `data/processed/powerbi_sales.csv`.
3. In Power Query, set `Order Date` and `Ship Date` to Date, numeric fields to Decimal/Whole Number, and trim text columns. Keep `Profit Margin` as Decimal Number.

## Model
For a one-table portfolio dashboard, the cleaned fact table can be used directly. For a star model, create date, product, customer and geography dimensions, but that transformation is a manual Power BI step and is not generated here.

## Required visuals
- KPI cards: Total Revenue, Total Profit, Total Orders, Average Order Value, Profit Margin.
- Line chart: Order Date/Month on axis and Sales on values.
- Column chart: Year vs Sales.
- Column charts: Category vs Sales and Region vs Sales.
- Profit by category column chart.
- Segment sales column chart.
- Top 10 products: rank Product Name by Sales and filter TopN = 10.
- Slicers: Order Date, Region, Category, Segment.

## Build and save
1. Load `powerbi_sales.csv`.
2. Create the measures in `dax_measures.md`.
3. Add the visuals and slicers above to a report canvas.
4. Format titles, currency, thousands separators and tooltips.
5. Test slicers and DAX totals.
6. Choose **File > Save As** and save a genuine `.pbix` in `powerbi/`. This project does not generate that file.
