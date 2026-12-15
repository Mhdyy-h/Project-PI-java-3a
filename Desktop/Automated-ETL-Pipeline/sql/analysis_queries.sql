
-- 1. Display all sales
SELECT *
FROM sales;


-- 2. Total revenue
SELECT
    SUM(revenue) AS total_revenue
FROM sales;


-- 3. Total profit
SELECT
    SUM(profit) AS total_profit
FROM sales;


-- 4. Total orders
SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM sales;


-- 5. Revenue by region
SELECT
    region,
    SUM(revenue) AS total_revenue
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;


-- 6. Revenue by category
SELECT
    category,
    SUM(revenue) AS total_revenue
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;


-- 7. Top 5 products
SELECT
    product,
    SUM(revenue) AS total_revenue
FROM sales
GROUP BY product
ORDER BY total_revenue DESC;


-- 8. Monthly revenue
SELECT
    strftime('%Y-%m', order_date) AS month,
    SUM(revenue) AS monthly_revenue
FROM sales
GROUP BY month
ORDER BY month;


-- 9. Average profit margin
SELECT
    AVG(profit_margin_pct) AS average_margin
FROM sales;


-- 10. Orders by payment method
SELECT
    payment_method,
    COUNT(*) AS total_orders
FROM sales
GROUP BY payment_method
ORDER BY total_orders DESC;
