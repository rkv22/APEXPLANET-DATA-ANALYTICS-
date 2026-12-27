-- =============================================================================
-- TASK 2 (Day 7-8): SQL Fundamentals
-- Database: SQLite (superstore_analytics.db)
-- Topics Covered: SELECT, WHERE, ORDER BY, LIMIT, GROUP BY, HAVING, JOINs
-- =============================================================================

-- 1. SELECT & LIMIT: Preview top 10 orders from sales_orders
-- QUERY_NAME: f01_preview_orders
SELECT
    order_id,
    order_date,
    customer_name,
    segment,
    category,
    sub_category,
    sales,
    profit
FROM sales_orders
LIMIT 10;

-- 2. WHERE & ORDER BY: High-value Technology orders ($2,000+) sorted by profit
-- QUERY_NAME: f02_high_value_tech_orders
SELECT
    order_id,
    order_date,
    state,
    product_name,
    sales,
    discount,
    profit
FROM sales_orders
WHERE category = 'Technology'
  AND sales >= 2000
ORDER BY profit DESC
LIMIT 15;

-- 3. WHERE with BETWEEN, IN & LIKE: Orders in Q4 2023 across East/West regions
-- QUERY_NAME: f03_q4_east_west_orders
SELECT
    order_id,
    order_date,
    region,
    state,
    sub_category,
    sales,
    profit
FROM sales_orders
WHERE order_date BETWEEN '2023-10-01' AND '2023-12-31'
  AND region IN ('East', 'West')
  AND product_name LIKE '%Pro Model%'
ORDER BY order_date ASC, sales DESC
LIMIT 20;

-- 4. GROUP BY & Aggregations: Sales, Profit, Orders, and Avg Margin by Category
-- QUERY_NAME: f04_category_aggregations
SELECT
    category,
    COUNT(*) AS total_line_items,
    COUNT(DISTINCT order_id) AS unique_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(sales), 2) AS avg_order_sales,
    ROUND((SUM(profit) / SUM(sales)) * 100, 2) AS profit_margin_pct
FROM sales_orders
GROUP BY category
ORDER BY total_sales DESC;

-- 5. GROUP BY & HAVING: Sub-categories generating > $350,000 in sales OR negative total profit
-- QUERY_NAME: f05_subcategory_having_filter
SELECT
    category,
    sub_category,
    COUNT(*) AS order_count,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(discount) * 100, 2) AS avg_discount_pct
FROM sales_orders
GROUP BY category, sub_category
HAVING SUM(sales) > 350000 OR SUM(profit) < 0
ORDER BY total_profit ASC;

-- 6. INNER JOIN (Star Schema): Join fact_orders with dim_products and dim_regions
-- QUERY_NAME: f06_inner_join_region_category
SELECT
    r.region,
    p.category,
    COUNT(f.order_id) AS order_count,
    ROUND(SUM(f.sales), 2) AS total_sales,
    ROUND(SUM(f.profit), 2) AS total_profit
FROM fact_orders f
INNER JOIN dim_products p ON f.product_id = p.product_id
INNER JOIN dim_regions r  ON f.state = r.state
GROUP BY r.region, p.category
ORDER BY r.region ASC, total_sales DESC;

-- 7. LEFT JOIN: Audit customers and identify frequent buyers (7+ orders)
-- QUERY_NAME: f07_left_join_customer_activity
SELECT
    c.customer_id,
    c.customer_name,
    c.primary_segment,
    COUNT(f.order_id) AS total_orders,
    ROUND(COALESCE(SUM(f.sales), 0), 2) AS total_spend,
    ROUND(COALESCE(SUM(f.profit), 0), 2) AS total_profit_generated
FROM dim_customers c
LEFT JOIN fact_orders f ON c.customer_id = f.customer_id
GROUP BY c.customer_id, c.customer_name, c.primary_segment
HAVING COUNT(f.order_id) >= 7
ORDER BY total_spend DESC
LIMIT 15;

-- 8. Multi-Table JOIN: Complete Order Line Inspection across all 4 star-schema tables
-- QUERY_NAME: f08_multi_table_join_detail
SELECT
    f.order_id,
    f.order_date,
    c.customer_name,
    c.primary_segment,
    r.region,
    r.state,
    p.category,
    p.sub_category,
    p.product_name,
    f.quantity,
    f.sales,
    f.profit
FROM fact_orders f
INNER JOIN dim_customers c ON f.customer_id = c.customer_id
INNER JOIN dim_products  p ON f.product_id = p.product_id
INNER JOIN dim_regions   r ON f.state = r.state
ORDER BY f.sales DESC
LIMIT 15;
