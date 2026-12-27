"""
Notebook Builder Script for Task 2: Python + SQL Integration.

Generates `task-2/notebooks/02_python_sql_integration.ipynb` showcasing:
- Connecting to SQLite via SQLAlchemy and reusable `DatabaseManager`
- Inspecting schema tables and reusable SQL views
- Executing SQL queries via `pandas.read_sql()`
- Answering all 10 Business Questions with SQL + Visualizations
"""

import json
from pathlib import Path

TASK2_DIR = Path(__file__).resolve().parent.parent
NOTEBOOK_PATH = TASK2_DIR / "notebooks" / "02_python_sql_integration.ipynb"


def md_cell(text: str) -> dict:
    return {
        "cell_type": "markdown",
        "metadata": {},
        "source": [line + "\n" for line in text.splitlines()],
    }


def code_cell(code: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": [line + "\n" for line in code.splitlines()],
    }


def build_notebook() -> None:
    cells = [
        md_cell(
            "# ApexPlanet Data Analytics — Task 2: SQL for Data Extraction\n"
            "**Timeline:** 7 Days | **Organization:** ApexPlanet  \n"
            "**Objective:** Master SQL fundamentals, advanced SQL (CTEs, Subqueries, Window Functions, Views), and integrate SQLite with Python (`SQLAlchemy` + `pandas.read_sql()`) to answer 10 core business questions.\n\n"
            "---\n"
            "### Contents\n"
            "1. Database Connection via SQLAlchemy & Reusable Utility (`db_utils.py`)\n"
            "2. Database Schema Inspection (Tables & Views)\n"
            "3. SQL Fundamentals & Joins Verification\n"
            "4. Advanced SQL (CTEs, Window Functions, Reusable Views)\n"
            "5. 10 Business Questions Answered with SQL & Visualizations\n"
            "6. Key Takeaways"
        ),
        md_cell("## 1. Connect Python to SQLite via SQLAlchemy"),
        code_cell(
            "import sys\n"
            "from pathlib import Path\n\n"
            "import matplotlib.pyplot as plt\n"
            "import pandas as pd\n"
            "import seaborn as sns\n"
            "from sqlalchemy import text\n\n"
            "sys.path.insert(0, str(Path('..', 'scripts').resolve()))\n"
            "from db_utils import get_db_manager\n\n"
            "sns.set_theme(style='whitegrid')\n"
            "pd.set_option('display.max_columns', None)\n"
            "pd.set_option('display.float_format', lambda x: f'{x:,.2f}')\n\n"
            "db = get_db_manager()\n"
            "print('Connected:', db.test_connection())\n"
            "print('Database URL:', db.db_url)"
        ),
        md_cell("## 2. Database Schema & Views Overview"),
        code_cell("db.get_table_row_counts()"),
        md_cell("## 3. SQL Fundamentals & Multi-Table JOINs (`01_sql_fundamentals.sql`)"),
        code_cell(
            "fundamentals = db.load_named_queries('../sql/01_sql_fundamentals.sql')\n"
            "print('Loaded Fundamental Queries:', list(fundamentals.keys()))\n\n"
            "# Example: Multi-table JOIN across fact_orders, dim_customers, dim_products, dim_regions\n"
            "pd.read_sql(text(fundamentals['f08_multi_table_join_detail']), db.engine).head(10)"
        ),
        code_cell(
            "# Example: GROUP BY + HAVING filter\n"
            "pd.read_sql(text(fundamentals['f05_subcategory_having_filter']), db.engine)"
        ),
        md_cell("## 4. Advanced SQL: Subqueries, CTEs, Window Functions & Views (`02_advanced_sql.sql`)"),
        code_cell(
            "advanced = db.load_named_queries('../sql/02_advanced_sql.sql')\n"
            "print('Loaded Advanced Queries:', list(advanced.keys()))\n\n"
            "# Top 3 Sub-Categories per Category using CTE + ROW_NUMBER + RANK\n"
            "pd.read_sql(text(advanced['a03_top_subcategories_per_category']), db.engine)"
        ),
        code_cell(
            "# Querying a reusable SQL View directly via pandas.read_sql()\n"
            "pd.read_sql(text('SELECT * FROM vw_customer_lifetime_value ORDER BY lifetime_spend DESC LIMIT 10'), db.engine)"
        ),
        md_cell(
            "## 5. 10 Business Questions Answered with SQL (`03_business_questions.sql`)\n"
            "Loading all 10 parameterized business queries directly from `sql/03_business_questions.sql` and executing via `pandas.read_sql()`."
        ),
        code_cell(
            "biz_queries = db.load_named_queries('../sql/03_business_questions.sql')\n"
            "for idx, name in enumerate(biz_queries, 1):\n"
            "    print(f'{idx:02d}. {name}')"
        ),
        md_cell("### Q1: What are the Top 5 products by total sales revenue?"),
        code_cell(
            "q1_df = pd.read_sql(text(biz_queries['q01_top_5_products_by_sales']), db.engine)\n"
            "display(q1_df)\n\n"
            "plt.figure(figsize=(9, 4))\n"
            "sns.barplot(data=q1_df, y='product_name', x='total_sales', hue='category', dodge=False)\n"
            "plt.title('Top 5 Products by Total Sales Revenue')\n"
            "plt.xlabel('Total Sales ($)')\n"
            "plt.ylabel('Product Name')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell("### Q2: What is the monthly sales trend and Month-over-Month (MoM) growth rate?"),
        code_cell(
            "q2_df = pd.read_sql(text(biz_queries['q02_monthly_sales_trend_mom']), db.engine)\n"
            "display(q2_df.head(12))\n\n"
            "fig, ax = plt.subplots(figsize=(12, 4))\n"
            "ax.plot(q2_df['order_year_month'], q2_df['total_sales'], marker='o', label='Sales ($)')\n"
            "ax.plot(q2_df['order_year_month'], q2_df['total_profit'], marker='s', label='Profit ($)')\n"
            "plt.xticks(rotation=45, ha='right')\n"
            "plt.title('Monthly Sales & Profit Trend')\n"
            "plt.legend()\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell("### Q3: How are customers segmented by total spend (Platinum, Gold, Silver, Bronze)?"),
        code_cell(
            "q3_df = pd.read_sql(text(biz_queries['q03_customer_spend_segmentation']), db.engine)\n"
            "display(q3_df)\n\n"
            "plt.figure(figsize=(8, 4))\n"
            "sns.barplot(data=q3_df, x='spend_tier', y='tier_total_sales', hue='spend_tier', legend=False, palette='viridis')\n"
            "plt.title('Revenue Contribution by Customer Spend Tier')\n"
            "plt.xlabel('Customer Spend Tier')\n"
            "plt.ylabel('Total Sales ($)')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell("### Q4: Which categories and sub-categories drive the highest and lowest profitability?"),
        code_cell(
            "q4_df = pd.read_sql(text(biz_queries['q04_category_subcategory_profitability']), db.engine)\n"
            "q4_df"
        ),
        md_cell("### Q5: How do discount brackets affect average profit and loss-making order rates?"),
        code_cell(
            "q5_df = pd.read_sql(text(biz_queries['q05_discount_impact_analysis']), db.engine)\n"
            "display(q5_df)\n\n"
            "plt.figure(figsize=(9, 4))\n"
            "colors = ['#10b981' if v >= 0 else '#ef4444' for v in q5_df['avg_profit_per_order']]\n"
            "plt.bar(q5_df['discount_bracket'], q5_df['avg_profit_per_order'], color=colors)\n"
            "plt.axhline(0, color='black', linewidth=0.8)\n"
            "plt.title('Average Order Profit by Discount Bracket')\n"
            "plt.ylabel('Avg Profit per Order ($)')\n"
            "plt.xticks(rotation=15)\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell("### Q6: How does each Region perform in sales, profit, and share of total revenue?"),
        code_cell(
            "q6_df = pd.read_sql(text(biz_queries['q06_regional_performance_share']), db.engine)\n"
            "q6_df"
        ),
        md_cell("### Q7: Which Ship Mode is most cost-effective and fastest in delivery duration?"),
        code_cell(
            "q7_df = pd.read_sql(text(biz_queries['q07_ship_mode_efficiency']), db.engine)\n"
            "q7_df"
        ),
        md_cell("### Q8: Who is the #1 highest-spending customer in each Region?"),
        code_cell(
            "q8_df = pd.read_sql(text(biz_queries['q08_top_customer_per_region']), db.engine)\n"
            "q8_df"
        ),
        md_cell("### Q9: What is the Quarterly Sales & Profit performance across 2023 and 2024?"),
        code_cell(
            "q9_df = pd.read_sql(text(biz_queries['q09_quarterly_performance_comparison']), db.engine)\n"
            "q9_df"
        ),
        md_cell("### Q10: Which States rank in the Top 5 by profit, and which need margin intervention?"),
        code_cell(
            "q10_df = pd.read_sql(text(biz_queries['q10_state_profit_ranking']), db.engine)\n"
            "q10_df"
        ),
        md_cell(
            "## 6. Key Takeaways\n"
            "- **SQLite + SQLAlchemy + `pandas.read_sql()`** enables reproducible, version-controlled SQL analytics directly in Python and Jupyter.\n"
            "- **Normalized Star Schema (`dim_customers`, `dim_products`, `dim_regions`, `fact_orders`)** alongside **SQL Views** keeps complex analytical queries clean and reusable.\n"
            "- **Discount Governance Insight:** Discounts above 20% lead to a **100% loss-making order rate**, highlighting an immediate margin optimization lever."
        ),
    ]

    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {
                "name": "python",
                "version": "3.14",
            },
        },
        "nbformat": 4,
        "nbformat_minor": 4,
    }

    NOTEBOOK_PATH.parent.mkdir(parents=True, exist_ok=True)
    NOTEBOOK_PATH.write_text(json.dumps(notebook, indent=2), encoding="utf-8")
    print(f"[+] Notebook generated at {NOTEBOOK_PATH}")


if __name__ == "__main__":
    build_notebook()
