-- =============================================================================
-- TASK 2 (Day 11-13): 10 Business Questions Answered with SQL
-- Database: SQLite (superstore_analytics.db)
-- Note: Each query is tagged with `-- QUERY_NAME: ...` for automated Python extraction.
-- =============================================================================

-- Q1: What are the Top 5 products by total sales revenue?
-- QUERY_NAME: q01_top_5_products_by_sales
SELECT
    product_id,
    product_name,
    category,
    sub_category,
    order_count,
    units_sold,
    total_sales,
    total_profit,
    profit_margin_pct
FROM vw_product_performance
ORDER BY total_sales DESC
LIMIT 5;

-- Q2: What is the monthly sales trend and Month-over-Month (MoM) growth rate?
-- QUERY_NAME: q02_monthly_sales_trend_mom
WITH monthly AS (
    SELECT
        order_year_month,
        total_orders,
        total_units,
        total_sales,
        total_profit,
        profit_margin_pct
    FROM vw_monthly_sales_summary
)
SELECT
    order_year_month,
    total_orders,
    total_units,
    total_sales,
    total_profit,
    profit_margin_pct,
    LAG(total_sales) OVER (ORDER BY order_year_month) AS prev_month_sales,
    ROUND(
        ((total_sales - LAG(total_sales) OVER (ORDER BY order_year_month))
        / NULLIF(LAG(total_sales) OVER (ORDER BY order_year_month), 0)) * 100,
        2
    ) AS mom_sales_growth_pct
FROM monthly
ORDER BY order_year_month;

-- Q3: How are customers segmented by total spend (Platinum, Gold, Silver, Bronze)?
-- QUERY_NAME: q03_customer_spend_segmentation
WITH customer_tiers AS (
    SELECT
        customer_id,
        customer_name,
        total_orders,
        lifetime_spend,
        lifetime_profit,
        CASE
            WHEN lifetime_spend >= 12000 THEN 'Platinum ($12k+)'
            WHEN lifetime_spend >= 9000  THEN 'Gold ($9k - $12k)'
            WHEN lifetime_spend >= 6000  THEN 'Silver ($6k - $9k)'
            ELSE 'Bronze (< $6k)'
        END AS spend_tier
    FROM vw_customer_lifetime_value
)
SELECT
    spend_tier,
    COUNT(*) AS customer_count,
    ROUND(AVG(total_orders), 2) AS avg_orders_per_customer,
    ROUND(SUM(lifetime_spend), 2) AS tier_total_sales,
    ROUND(SUM(lifetime_profit), 2) AS tier_total_profit,
    ROUND((SUM(lifetime_spend) * 100.0) / (SELECT SUM(lifetime_spend) FROM customer_tiers), 2) AS revenue_share_pct
FROM customer_tiers
GROUP BY spend_tier
ORDER BY tier_total_sales DESC;

-- Q4: Which categories and sub-categories drive the highest and lowest profitability?
-- QUERY_NAME: q04_category_subcategory_profitability
SELECT
    p.category,
    p.sub_category,
    COUNT(f.order_id) AS total_orders,
    SUM(f.quantity) AS total_units,
    ROUND(SUM(f.sales), 2) AS total_sales,
    ROUND(SUM(f.profit), 2) AS total_profit,
    ROUND((SUM(f.profit) / NULLIF(SUM(f.sales), 0)) * 100, 2) AS profit_margin_pct,
    RANK() OVER (ORDER BY SUM(f.profit) DESC) AS profitability_rank
FROM fact_orders f
INNER JOIN dim_products p ON f.product_id = p.product_id
GROUP BY p.category, p.sub_category
ORDER BY total_profit DESC;

-- Q5: How do discount brackets affect average profit and loss-making order rates?
-- QUERY_NAME: q05_discount_impact_analysis
SELECT
    CASE
        WHEN discount = 0 THEN '0% (No Discount)'
        WHEN discount <= 0.10 THEN '1% - 10%'
        WHEN discount <= 0.20 THEN '11% - 20%'
        WHEN discount <= 0.30 THEN '21% - 30%'
        ELSE '> 30% (Heavy Discount)'
    END AS discount_bracket,
    COUNT(*) AS order_count,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(profit), 2) AS avg_profit_per_order,
    ROUND(AVG(profit_margin_pct), 2) AS avg_margin_pct,
    SUM(CASE WHEN profit < 0 THEN 1 ELSE 0 END) AS loss_making_orders,
    ROUND((SUM(CASE WHEN profit < 0 THEN 1.0 ELSE 0.0 END) / COUNT(*)) * 100, 2) AS loss_order_rate_pct
FROM sales_orders
GROUP BY discount_bracket
ORDER BY avg_margin_pct DESC;

-- Q6: How does each Region perform in sales, profit, and share of total revenue?
-- QUERY_NAME: q06_regional_performance_share
WITH regional AS (
    SELECT
        r.region,
        COUNT(DISTINCT f.order_id) AS total_orders,
        COUNT(DISTINCT f.customer_id) AS unique_customers,
        ROUND(SUM(f.sales), 2) AS total_sales,
        ROUND(SUM(f.profit), 2) AS total_profit,
        ROUND((SUM(f.profit) / NULLIF(SUM(f.sales), 0)) * 100, 2) AS profit_margin_pct
    FROM fact_orders f
    INNER JOIN dim_regions r ON f.state = r.state
    GROUP BY r.region
)
SELECT
    *,
    ROUND((total_sales * 100.0) / SUM(total_sales) OVER (), 2) AS revenue_share_pct,
    RANK() OVER (ORDER BY total_profit DESC) AS profit_rank
FROM regional
ORDER BY total_sales DESC;

-- Q7: Which Ship Mode is most cost-effective and fastest in delivery duration?
-- QUERY_NAME: q07_ship_mode_efficiency
SELECT
    ship_mode,
    COUNT(*) AS total_orders,
    ROUND(AVG(shipping_days), 2) AS avg_shipping_days,
    MIN(shipping_days) AS min_shipping_days,
    MAX(shipping_days) AS max_shipping_days,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND((SUM(profit) / NULLIF(SUM(sales), 0)) * 100, 2) AS profit_margin_pct
FROM sales_orders
GROUP BY ship_mode
ORDER BY total_orders DESC;

-- Q8: Who is the #1 highest-spending customer in each Region? (Window Function)
-- QUERY_NAME: q08_top_customer_per_region
WITH regional_customer_spend AS (
    SELECT
        r.region,
        c.customer_id,
        c.customer_name,
        COUNT(f.order_id) AS orders_in_region,
        ROUND(SUM(f.sales), 2) AS region_sales,
        ROUND(SUM(f.profit), 2) AS region_profit,
        ROW_NUMBER() OVER (
            PARTITION BY r.region
            ORDER BY SUM(f.sales) DESC
        ) AS rn
    FROM fact_orders f
    INNER JOIN dim_customers c ON f.customer_id = c.customer_id
    INNER JOIN dim_regions   r ON f.state = r.state
    GROUP BY r.region, c.customer_id, c.customer_name
)
SELECT
    region,
    customer_id,
    customer_name,
    orders_in_region,
    region_sales,
    region_profit
FROM regional_customer_spend
WHERE rn = 1
ORDER BY region_sales DESC;

-- Q9: What is the Quarterly Sales & Profit performance across 2023 and 2024?
-- QUERY_NAME: q09_quarterly_performance_comparison
SELECT
    order_year,
    order_quarter,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_sales,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND((SUM(profit) / NULLIF(SUM(sales), 0)) * 100, 2) AS profit_margin_pct,
    ROUND(
        SUM(sales) - LAG(SUM(sales)) OVER (ORDER BY order_quarter),
        2
    ) AS qoq_sales_change
FROM sales_orders
GROUP BY order_year, order_quarter
ORDER BY order_quarter;

-- Q10: Which States rank in the Top 5 by profit, and which need margin intervention?
-- QUERY_NAME: q10_state_profit_ranking
WITH state_summary AS (
    SELECT
        r.state,
        r.region,
        COUNT(f.order_id) AS total_orders,
        ROUND(SUM(f.sales), 2) AS total_sales,
        ROUND(SUM(f.profit), 2) AS total_profit,
        ROUND(AVG(f.discount) * 100, 2) AS avg_discount_pct,
        ROUND((SUM(f.profit) / NULLIF(SUM(f.sales), 0)) * 100, 2) AS profit_margin_pct
    FROM fact_orders f
    INNER JOIN dim_regions r ON f.state = r.state
    GROUP BY r.state, r.region
)
SELECT
    *,
    RANK() OVER (ORDER BY total_profit DESC) AS profit_rank
FROM state_summary
ORDER BY profit_rank ASC;
