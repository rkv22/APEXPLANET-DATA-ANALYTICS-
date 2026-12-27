# 🗄️ TASK - 2: SQL for Data Extraction

**Timeline:** 7 Days  
**Organization:** ApexPlanet  
**Domain:** Retail & E-Commerce Sales Analytics  
**Database Engine:** SQLite 3 (`superstore_analytics.db`) + SQLAlchemy (`>=2.0.0`)

---

## 🎯 Objective
Master SQL queries for data extraction, relational modeling, and business analysis—from fundamental filtering and multi-table `JOIN`s to CTEs, window functions, reusable database views, and automated Python + `pandas.read_sql()` workflows.

---

## 📂 Task 2 Directory Structure

```text
task-2/
├── data/
│   └── superstore_analytics.db            # SQLite DB with flat table, star schema & views
├── sql/
│   ├── 01_sql_fundamentals.sql            # Day 7-8: SELECT, WHERE, ORDER BY, LIMIT, GROUP BY, HAVING, JOINs
│   ├── 02_advanced_sql.sql                # Day 9-10: Subqueries, CTEs (WITH), Window Functions, Views
│   └── 03_business_questions.sql          # Day 11-13: 10 real-world Business Questions in SQL
├── scripts/
│   ├── db_utils.py                        # Reusable SQLAlchemy DatabaseManager utility
│   ├── setup_database.py                  # Imports Task 1 cleaned CSV into SQLite + builds star schema & views
│   ├── run_sql_queries.py                 # Executes all SQL files, generates charts & markdown report
│   └── create_task2_notebook.py           # Generates the Python + SQL integration notebook
├── notebooks/
│   └── 02_python_sql_integration.ipynb    # Executed Jupyter Notebook (SQLAlchemy + pandas.read_sql + visuals)
├── reports/
│   ├── SQL_Insights_Report.md             # Full tabular answers & highlights for all 10 business questions
│   ├── top_5_products_sales.png           # Chart: Top 5 Products by Revenue
│   ├── monthly_sales_growth.png           # Chart: Monthly Sales & MoM Growth %
│   └── customer_spend_segmentation.png    # Chart: Customer Spend Tier Breakdown
├── requirements.txt                       # Project dependencies
└── README.md                              # Complete Task 2 documentation
```

---

## 🗓️ Activity Breakdown

### 1. Day 7–8: SQL Fundamentals (`sql/01_sql_fundamentals.sql`)
- Imported the cleaned 5,000-row Superstore Sales dataset (`task-1/data/processed/superstore_sales_cleaned.csv`) into SQLite via `scripts/setup_database.py`.
- Designed both a flat analytical table (`sales_orders`) and a normalized **Star Schema**:
  - `fact_orders` (5,000 rows, indexed on `order_date`, `customer_id`, `product_id`, `state`)
  - `dim_customers` (700 unique customers)
  - `dim_products` (3,006 unique products)
  - `dim_regions` (12 US states across 4 regions)
- Practiced core clauses: `SELECT`, `WHERE` (`BETWEEN`, `IN`, `LIKE`), `ORDER BY`, `LIMIT`, `GROUP BY`, `HAVING`, `INNER JOIN`, `LEFT JOIN`, and 4-table `JOIN`s.

### 2. Day 9–10: Advanced SQL (`sql/02_advanced_sql.sql`)
- **Subqueries:** Scalar threshold filtering (`3x AVG(sales)`) and correlated subqueries comparing state profit against regional averages.
- **CTEs (`WITH` clause):** Multi-step analytical pipelines for sub-category rankings, monthly growth, and segment tiers.
- **Window Functions:**
  - `ROW_NUMBER()`, `RANK()`, and `DENSE_RANK()` with `PARTITION BY`
  - `LAG()` and `LEAD()` for Month-over-Month (MoM) comparisons
  - `SUM() OVER (ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW)` for cumulative revenue
- **Reusable SQL Views:**
  - `vw_monthly_sales_summary` (23 monthly periods)
  - `vw_customer_lifetime_value` (700 customer profiles)
  - `vw_product_performance` (3,006 product summaries)

### 3. Day 11–13: Python + SQL Integration & 10 Business Questions
- Built a reusable database utility module (`scripts/db_utils.py`) featuring the `DatabaseManager` class (`test_connection()`, `query_df()`, `execute_statement()`, `execute_sql_file()`, `load_named_queries()`, `write_dataframe()`, `get_table_row_counts()`).
- Integrated SQLite with Python/Jupyter using `SQLAlchemy` and `pandas.read_sql()` in `notebooks/02_python_sql_integration.ipynb`.
- Answered **10 Business Questions** in `sql/03_business_questions.sql`:
  1. **Top 5 Products by Sales Revenue** (`q01_top_5_products_by_sales`)
  2. **Monthly Sales Trend & MoM Growth %** (`q02_monthly_sales_trend_mom`)
  3. **Customer Segmentation by Spend Tier** (`q03_customer_spend_segmentation`)
  4. **Category & Sub-Category Profitability Ranking** (`q04_category_subcategory_profitability`)
  5. **Discount Bracket Impact on Margins & Loss Rate** (`q05_discount_impact_analysis`)
  6. **Regional Revenue Share & Profit Rank** (`q06_regional_performance_share`)
  7. **Shipping Mode Delivery Speed & Margin Efficiency** (`q07_ship_mode_efficiency`)
  8. **#1 Highest-Spending Customer per Region** (`q08_top_customer_per_region`)
  9. **Quarterly Sales & QoQ Performance Comparison** (`q09_quarterly_performance_comparison`)
  10. **State Profitability Ranking** (`q10_state_profit_ranking`)

---

## 📊 Key SQL Insights Summary

| Focus Area | Key Finding from SQL Extraction |
| :--- | :--- |
| **Top Revenue Product** | `Furnishings Pro Model 9` (Furniture) generated **\$13,211.79** in sales (**\$1,433.52** profit); `Accessories Pro Model 38` led margins among top 5 at **29.32%**. |
| **Discount Impact** | `0%` discount orders had a **24.92%** avg margin and **0.00%** loss rate; `>30%` discounts suffered a **-57.97%** avg margin and **100.00%** loss-making orders. |
| **Customer Tiers** | **Gold (\$9k–\$12k)** customers (229) contributed **38.23%** of revenue; **Platinum (\$12k+)** (96) contributed **21.60%**. |
| **Regional Leader** | **East** led total revenue (**\$1,656,936.62**, **26.47%** share) and profit (**\$146,105.54**), while **West** achieved the highest profit margin (**9.62%**). |
| **Top State** | **North Carolina** (South) ranked #1 in profitability (**\$68,226.10** profit, **12.54%** margin). |

Full SQL query outputs and charts are available in [reports/SQL_Insights_Report.md](./reports/SQL_Insights_Report.md).

---

## 🚀 How to Run Task 2

From the repository root (with `.venv` activated):

```bash
# 1. Build SQLite database, star schema & reusable views
python task-2/scripts/setup_database.py

# 2. Verify all SQL files, generate charts & SQL Insights Report
python task-2/scripts/run_sql_queries.py

# 3. Open the Python + SQL Integration Notebook
jupyter notebook task-2/notebooks/02_python_sql_integration.ipynb
```

### Using the Reusable Database Utility (`db_utils.py`)
```python
from task_2_scripts.db_utils import get_db_manager  # or add task-2/scripts to sys.path

db = get_db_manager()
df_top5 = db.query_df("SELECT * FROM vw_product_performance ORDER BY total_sales DESC LIMIT 5")
```

---

## 📦 Deliverables Checklist
- [x] SQLite database populated with cleaned dataset & star schema (`task-2/data/superstore_analytics.db`)
- [x] SQL Fundamentals, Advanced SQL & 10 Business Questions (`.sql` files in `task-2/sql/`)
- [x] Reusable SQLAlchemy Database Utility (`task-2/scripts/db_utils.py`)
- [x] Executed Python + SQL Integration Notebook (`task-2/notebooks/02_python_sql_integration.ipynb`)
- [x] Executive SQL Insights Report & Visuals (`task-2/reports/`)

### 📣 LinkedIn Post Deliverable
> Task 2 done! Mastered SQL queries for business insights. Integrated Python with SQLite for automated data extraction. #SQL #DataAnalytics

---

## 👤 Author
**Rohit Kumar Verma**  
GitHub: [@rkv22](https://github.com/rkv22)
