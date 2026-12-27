-- =============================================================================
-- TASK 2 (Day 9-10): Advanced SQL
-- Database: SQLite (superstore_analytics.db)
-- Topics Covered: Subqueries, CTEs (WITH), Window Functions (ROW_NUMBER, RANK,
--                 DENSE_RANK, LAG, LEAD), and Reusable SQL Views
-- =============================================================================

-- -----------------------------------------------------------------------------
-- PART A: REUSABLE VIEWS
-- -----------------------------------------------------------------------------

DROP VIEW IF EXISTS vw_monthly_sales_summary;
CREATE VIEW vw_monthly_sales_summary AS
SELECT
    order_year,
    order_month,
    order_year_month,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(quantity) AS total_units,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND((SUM(profit) / NULLIF(SUM(sales), 0)) * 100, 2) AS profit_margin_pct
FROM sales_orders
GROUP BY order_year, order_month, order_year_month
ORDER BY order_year_month;

DROP VIEW IF EXISTS vw_customer_lifetime_value;
CREATE VIEW vw_customer_lifetime_value AS
SELECT
    c.customer_id,
    c.customer_name,
    c.primary_segment,
    COUNT(f.order_id) AS total_orders,
    SUM(f.quantity) AS total_units,
    ROUND(SUM(f.sales), 2) AS lifetime_spend,
    ROUND(SUM(f.profit), 2) AS lifetime_profit,
    ROUND(AVG(f.sales), 2) AS avg_order_value,
    MIN(f.order_date) AS first_order_date,
    MAX(f.order_date) AS last_order_date
FROM dim_customers c
INNER JOIN fact_orders f ON c.customer_id = f.customer_id
GROUP BY c.customer_id, c.customer_name, c.primary_segment;

DROP VIEW IF EXISTS vw_product_performance;
CREATE VIEW vw_product_performance AS
SELECT
    p.product_id,
    p.product_name,
    p.category,
    p.sub_category,
    COUNT(f.order_id) AS order_count,
    SUM(f.quantity) AS units_sold,
    ROUND(SUM(f.sales), 2) AS total_sales,
    ROUND(SUM(f.profit), 2) AS total_profit,
    ROUND(AVG(f.discount) * 100, 2) AS avg_discount_pct,
    ROUND((SUM(f.profit) / NULLIF(SUM(f.sales), 0)) * 100, 2) AS profit_margin_pct
FROM dim_products p
INNER JOIN fact_orders f ON p.product_id = f.product_id
GROUP BY p.product_id, p.product_name, p.category, p.sub_category;

-- -----------------------------------------------------------------------------
-- PART B: SUBQUERIES
-- -----------------------------------------------------------------------------

-- 1. Scalar Subquery: Orders whose sales exceed 3x the overall average order value
-- QUERY_NAME: a01_above_avg_orders_subquery
SELECT
    order_id,
    order_date,
    category,
    sub_category,
    sales,
    profit,
    ROUND((SELECT AVG(sales) FROM sales_orders), 2) AS overall_avg_sales
FROM sales_orders
WHERE sales > 3 * (SELECT AVG(sales) FROM sales_orders)
ORDER BY sales DESC
LIMIT 15;

-- 2. Correlated Subquery: States performing above their own Region's average profit
-- QUERY_NAME: a02_states_above_region_avg
SELECT
    s1.region,
    s1.state,
    ROUND(SUM(s1.sales), 2) AS state_sales,
    ROUND(SUM(s1.profit), 2) AS state_profit
FROM sales_orders s1
GROUP BY s1.region, s1.state
HAVING SUM(s1.profit) > (
    SELECT AVG(region_state_profit)
    FROM (
        SELECT region, state, SUM(profit) AS region_state_profit
        FROM sales_orders
        GROUP BY region, state
    ) s2
    WHERE s2.region = s1.region
)
ORDER BY s1.region, state_profit DESC;

-- -----------------------------------------------------------------------------
-- PART C: CTEs (WITH CLAUSE) & WINDOW FUNCTIONS
-- -----------------------------------------------------------------------------

-- 3. CTE + ROW_NUMBER & RANK: Top 3 best-selling Sub-Categories within each Category
-- QUERY_NAME: a03_top_subcategories_per_category
WITH subcat_totals AS (
    SELECT
        category,
        sub_category,
        ROUND(SUM(sales), 2) AS total_sales,
        ROUND(SUM(profit), 2) AS total_profit
    FROM sales_orders
    GROUP BY category, sub_category
),
ranked_subcats AS (
    SELECT
        category,
        sub_category,
        total_sales,
        total_profit,
        ROW_NUMBER() OVER (PARTITION BY category ORDER BY total_sales DESC) AS sales_row_num,
        RANK() OVER (PARTITION BY category ORDER BY total_profit DESC) AS profit_rank
    FROM subcat_totals
)
SELECT *
FROM ranked_subcats
WHERE sales_row_num <= 3
ORDER BY category, sales_row_num;

-- 4. CTE + LAG & LEAD: Month-over-Month (MoM) Sales Growth & Next-Month Preview
-- QUERY_NAME: a04_mom_sales_lag_lead
WITH monthly AS (
    SELECT
        order_year_month,
        total_orders,
        total_sales,
        total_profit
    FROM vw_monthly_sales_summary
)
SELECT
    order_year_month,
    total_orders,
    total_sales,
    LAG(total_sales) OVER (ORDER BY order_year_month) AS prev_month_sales,
    LEAD(total_sales) OVER (ORDER BY order_year_month) AS next_month_sales,
    ROUND(
        ((total_sales - LAG(total_sales) OVER (ORDER BY order_year_month))
        / NULLIF(LAG(total_sales) OVER (ORDER BY order_year_month), 0)) * 100,
        2
    ) AS mom_growth_pct,
    ROUND(
        SUM(total_sales) OVER (ORDER BY order_year_month ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW),
        2
    ) AS cumulative_sales
FROM monthly
ORDER BY order_year_month;

-- 5. CTE + DENSE_RANK: Top Customers per Segment with Spend Tiering
-- QUERY_NAME: a05_top_customers_per_segment
WITH segment_ranked AS (
    SELECT
        customer_id,
        customer_name,
        primary_segment,
        total_orders,
        lifetime_spend,
        lifetime_profit,
        DENSE_RANK() OVER (
            PARTITION BY primary_segment
            ORDER BY lifetime_spend DESC
        ) AS segment_rank
    FROM vw_customer_lifetime_value
)
SELECT *
FROM segment_ranked
WHERE segment_rank <= 5
ORDER BY primary_segment, segment_rank;
