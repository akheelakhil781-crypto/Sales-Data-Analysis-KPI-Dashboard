# Sales Data Analysis & KPI Dashboard

## Project overview
An end-to-end beginner-to-intermediate portfolio project for cleaning retail sales data, calculating KPIs, producing EDA charts, preparing MySQL and Power BI inputs, and documenting reproducible analysis.

## Business problem
Retail stakeholders need a reliable view of revenue, profit, order volume, trends and segment/category/region performance.

## Objectives
- Clean and validate source data without silently deleting important records.
- Calculate KPIs from actual loaded data.
- Produce reproducible charts and analysis tables.
- Provide MySQL and Power BI implementation assets.

## Technologies
Python 3.12.3, Pandas, NumPy, Matplotlib, Seaborn, pytest, MySQL, Power BI Desktop, Git/GitHub.

## Dataset and attribution
Preferred source: [Sample Superstore dataset](https://www.kaggle.com/datasets/vivek468/superstore-dataset-final). Download it manually and review Kaggle's dataset terms/licensing. Rename/place the CSV as `data/raw/Sample - Superstore.csv`. This project does not download or redistribute the Kaggle dataset. `data/raw/demo_superstore.csv` is clearly synthetic demonstration data, not the real Superstore dataset, and may not be used to report real business performance.

## Folder structure
See the requested `data/`, `notebooks/`, `src/`, `sql/`, `powerbi/`, `reports/`, `screenshots/` and `tests/` directories.

## Installation
```powershell
cd "Sales-Data-Analysis-KPI-Dashboard"
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -U pip
python -m pip install -r requirements.txt
```

## Python execution
Real dataset:
```powershell
python main.py
```
Synthetic demo:
```powershell
python main.py --demo
```
The real-dataset command exits with instructions if the file is absent. Run notebook `notebooks/sales_analysis.ipynb` for an interactive workflow.

## MySQL setup
1. Create a private `.env` from `config.example.env`; never commit `.env`.
2. Run `sql/create_database.sql`, then `sql/create_tables.sql`.
3. Load `data/processed/cleaned_sales.csv` using MySQL Workbench import or a controlled `LOAD DATA` statement. Review MySQL's `local_infile` and secure-file settings before import.
4. Run `sql/sales_analysis_queries.sql`.
Credentials should come from environment variables in application code. The SQL scripts intentionally contain no real password.

## SQL examples
The SQL file contains 18 queries covering filtering, sorting, grouping, HAVING, aggregate functions, CASE, dates, categories, regions, products, monthly revenue, margins and year-over-year patterns. Parameterized application usage should bind values to named/positional parameters rather than concatenate user input.

## Power BI
Follow [powerbi/README.md](powerbi/README.md) and [powerbi/dax_measures.md](powerbi/dax_measures.md). No `.pbix` is included; Power BI Desktop must generate and save it.

## KPI definitions
- Total Revenue = sum(Sales).
- Total Profit = sum(Profit).
- Total Orders = count(distinct Order ID).
- Average Order Value = Total Revenue / Total Orders (0 when orders are zero).
- Profit Margin = Total Profit / Total Revenue * 100 (0 when revenue is zero).
- Period sales growth = (current period sales - prior period sales) / prior period sales * 100; unavailable/undefined growth is treated safely.

## Actual business insights
No results are hard-coded in this project. Generate `reports/*_analysis.csv`, charts and KPI output using the real dataset, then record verified observations here. A demo run can demonstrate functionality only and must not be presented as real business performance.

## Screenshots
The images below are generated analysis charts from the project workflow. They are not screenshots of an interactive Power BI dashboard or a committed `.pbix` file.

### Monthly sales trend
![Monthly sales trend](screenshots/monthly_sales_trend.png)

### Regional sales
![Regional sales](screenshots/region_sales.png)

### Segment sales
![Segment sales](screenshots/segment_sales.png)

### Category profit
![Category profit](screenshots/category_profit.png)

### Top 10 products
![Top 10 products](screenshots/top_10_products.png)

## Limitations
- Kaggle data is not bundled and must be downloaded manually.
- Synthetic demo data may not represent real Superstore distributions.
- SQL import and Power BI operation require manual local tools and credentials.
- The GitHub repository does not provide an interactive Power BI report; screenshots must be added for a visual dashboard preview.
- Shipping KPIs are included only when required date columns are present and valid.

## Future improvements
Star-schema modeling, incremental refresh, automated MySQL loading, forecast models and expanded customer analytics.

## Testing
```powershell
python -m pytest -v
```

## Git and GitHub
Do not push automatically. Example commands:
```powershell
git init
git add .
git commit -m "Initial commit: sales analytics portfolio project"
git branch -M main
git remote add origin https://github.com/<username>/<repository>.git
git push -u origin main
```
Review `.gitignore`, remove any private credentials/data, and create the GitHub repository before pushing.
