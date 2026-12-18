# DAX measures

Use these measures after the CSV's table is loaded (replace `Sales` with the actual table name if Power BI renames it).

```DAX
Total Revenue = SUM(Sales[Sales])

Total Profit = SUM(Sales[Profit])

Total Orders = DISTINCTCOUNT(Sales[Order ID])

Average Order Value =
DIVIDE([Total Revenue], [Total Orders], 0)

Profit Margin =
DIVIDE([Total Profit], [Total Revenue], 0)

Monthly Sales =
CALCULATE([Total Revenue], DATESMTD(Sales[Order Date]))

Sales Growth =
VAR CurrentSales = [Total Revenue]
VAR PreviousSales =
    CALCULATE([Total Revenue], DATEADD(Sales[Order Date], -1, MONTH))
RETURN
    DIVIDE(CurrentSales - PreviousSales, PreviousSales, BLANK())

Top 10 Product Sales =
VAR RankOfProduct =
    RANKX(ALL(Sales[Product Name]), [Total Revenue],, DESC, DENSE)
RETURN
    IF(RankOfProduct <= 10, [Total Revenue], BLANK())
```

Format revenue/profit/AOV as currency, profit margin and growth as percentages, and total orders as whole number.
