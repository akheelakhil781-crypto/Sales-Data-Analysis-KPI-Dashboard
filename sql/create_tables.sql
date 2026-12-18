USE sales_analytics;

CREATE TABLE IF NOT EXISTS sales (
    row_id INT NULL,
    order_id VARCHAR(30) NOT NULL,
    order_date DATE NOT NULL,
    ship_date DATE NULL,
    ship_mode VARCHAR(30) NULL,
    customer_id VARCHAR(30) NULL,
    customer_name VARCHAR(100) NULL,
    segment VARCHAR(30) NULL,
    country VARCHAR(60) NULL,
    city VARCHAR(60) NULL,
    state VARCHAR(60) NULL,
    postal_code VARCHAR(20) NULL,
    region VARCHAR(30) NULL,
    product_id VARCHAR(30) NULL,
    category VARCHAR(30) NULL,
    sub_category VARCHAR(30) NULL,
    product_name VARCHAR(255) NULL,
    sales DECIMAL(14,2) NOT NULL,
    quantity INT NULL,
    discount DECIMAL(6,4) NULL,
    profit DECIMAL(14,2) NULL,
    year INT NULL,
    month VARCHAR(7) NULL,
    PRIMARY KEY (row_id),
    INDEX idx_order_date (order_date),
    INDEX idx_region (region),
    INDEX idx_category (category),
    INDEX idx_segment (segment)
);

-- Import data/processed/cleaned_sales.csv after inspecting MySQL secure-file settings:
-- LOAD DATA LOCAL INFILE '/absolute/path/cleaned_sales.csv'
-- INTO TABLE sales
-- CHARACTER SET utf8mb4
-- FIELDS TERMINATED BY ',' ENCLOSED BY '"'
-- LINES TERMINATED BY '\n'
-- IGNORE 1 LINES
-- (row_id, order_id, @order_date, @ship_date, ship_mode, customer_id, customer_name,
--  segment, country, city, state, postal_code, region, product_id, category,
--  sub_category, product_name, sales, quantity, discount, profit, year, month)
-- SET order_date = STR_TO_DATE(@order_date, '%Y-%m-%d'),
--     ship_date = NULLIF(STR_TO_DATE(@ship_date, '%Y-%m-%d'), '');
