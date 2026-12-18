USE sales_analytics;

-- 1. All sales
SELECT * FROM sales LIMIT 100;
-- 2. WHERE: East region
SELECT order_id, order_date, sales, profit FROM sales WHERE region = 'East';
-- 3. ORDER BY: largest sales
SELECT order_id, product_name, sales FROM sales ORDER BY sales DESC LIMIT 20;
-- 4. COUNT: distinct orders
SELECT COUNT(DISTINCT order_id) AS total_orders FROM sales;
-- 5. SUM/AVG: revenue and average line sales
SELECT SUM(sales) AS revenue, AVG(sales) AS average_line_sales FROM sales;
-- 6. GROUP BY: category
SELECT category, SUM(sales) AS revenue, SUM(profit) AS profit FROM sales GROUP BY category;
-- 7. HAVING: categories above 1000 revenue
SELECT category, SUM(sales) AS revenue FROM sales GROUP BY category HAVING SUM(sales) > 1000;
-- 8. MAX: maximum line sale
SELECT MAX(sales) AS maximum_sale FROM sales;
-- 9. CASE: sales bands
SELECT order_id, sales,
       CASE WHEN sales >= 1000 THEN 'High'
            WHEN sales >= 250 THEN 'Medium'
            ELSE 'Low' END AS sales_band
FROM sales;
-- 10. Date range
SELECT * FROM sales WHERE order_date BETWEEN '2023-01-01' AND '2023-12-31';
-- 11. Region performance
SELECT region, SUM(sales) AS revenue, SUM(profit) AS profit,
       SUM(profit) / NULLIF(SUM(sales), 0) * 100 AS profit_margin_pct
FROM sales GROUP BY region ORDER BY revenue DESC;
-- 12. Top products
SELECT product_name, SUM(sales) AS revenue
FROM sales GROUP BY product_name ORDER BY revenue DESC LIMIT 10;
-- 13. Monthly revenue
SELECT DATE_FORMAT(order_date, '%Y-%m') AS month, SUM(sales) AS revenue
FROM sales GROUP BY DATE_FORMAT(order_date, '%Y-%m') ORDER BY month;
-- 14. Category profit margin
SELECT category, SUM(sales) AS revenue, SUM(profit) AS profit,
       SUM(profit) / NULLIF(SUM(sales), 0) * 100 AS profit_margin_pct
FROM sales GROUP BY category;
-- 15. Segment performance
SELECT segment, COUNT(DISTINCT order_id) AS orders, SUM(sales) AS revenue
FROM sales GROUP BY segment;
-- 16. Shipping duration
SELECT AVG(DATEDIFF(ship_date, order_date)) AS average_ship_days
FROM sales WHERE ship_date >= order_date;
-- 17. Monthly YoY comparison
WITH monthly AS (
  SELECT YEAR(order_date) AS sales_year, MONTH(order_date) AS sales_month, SUM(sales) AS revenue
  FROM sales GROUP BY YEAR(order_date), MONTH(order_date)
)
SELECT sales_year, sales_month, revenue,
       LAG(revenue) OVER (PARTITION BY sales_month ORDER BY sales_year) AS prior_year_revenue,
       (revenue - LAG(revenue) OVER (PARTITION BY sales_month ORDER BY sales_year))
         / NULLIF(LAG(revenue) OVER (PARTITION BY sales_month ORDER BY sales_year), 0) * 100 AS yoy_pct
FROM monthly;
-- 18. Parameterized example (bind :region in an application):
-- SELECT * FROM sales WHERE region = :region ORDER BY sales DESC;
