"""
Database Setup Script for Task 2 (SQL for Data Extraction).

Imports the cleaned Superstore dataset from Task 1 into a dedicated SQLite database
(`task-2/data/superstore_analytics.db`), creates both a flat analytical table
(`sales_orders`) and a normalized star schema (`dim_customers`, `dim_products`,
`dim_regions`, `fact_orders`), and registers reusable SQL views.
"""

from pathlib import Path
import sys
import pandas as pd

SCRIPT_DIR = Path(__file__).resolve().parent
TASK2_DIR = SCRIPT_DIR.parent
REPO_ROOT = TASK2_DIR.parent

sys.path.insert(0, str(SCRIPT_DIR))
from db_utils import DatabaseManager


CLEANED_CSV = REPO_ROOT / "task-1" / "data" / "processed" / "superstore_sales_cleaned.csv"
DB_PATH = TASK2_DIR / "data" / "superstore_analytics.db"
VIEWS_SQL_PATH = TASK2_DIR / "sql" / "02_advanced_sql.sql"


def build_database() -> None:
    if not CLEANED_CSV.exists():
        raise FileNotFoundError(
            f"Cleaned dataset not found at {CLEANED_CSV}. Run Task 1 data_cleaning.py first."
        )

    print(f"[*] Loading cleaned dataset from: {CLEANED_CSV}")
    df = pd.read_csv(CLEANED_CSV)
    print(f"[*] Loaded {len(df):,} rows and {len(df.columns)} columns.")

    db = DatabaseManager(db_path=DB_PATH)

    # 1. Flat analytical table (mirrors Task 1 table for single-table SQL practice)
    db.write_dataframe(df, "sales_orders", if_exists="replace")

    # 2. Normalized Star Schema for multi-table JOIN practice
    # dim_customers: unique customer_id with dominant segment
    dim_customers = (
        df.groupby(["customer_id", "customer_name"], as_index=False)
        .agg(
            primary_segment=("segment", lambda s: s.mode().iloc[0]),
            first_order_date=("order_date", "min"),
            last_order_date=("order_date", "max"),
        )
        .drop_duplicates(subset=["customer_id"])
    )
    db.write_dataframe(dim_customers, "dim_customers", if_exists="replace")

    # dim_products: unique product_id -> product_name, category, sub_category
    dim_products = df[
        ["product_id", "product_name", "category", "sub_category"]
    ].drop_duplicates(subset=["product_id"])
    db.write_dataframe(dim_products, "dim_products", if_exists="replace")

    # dim_regions: unique state -> city, region, country, postal_code
    dim_regions = (
        df[["state", "city", "region", "country", "postal_code"]]
        .drop_duplicates(subset=["state"])
        .reset_index(drop=True)
    )
    db.write_dataframe(dim_regions, "dim_regions", if_exists="replace")

    # fact_orders: transactional metrics referencing dimension keys
    fact_cols = [
        "row_id",
        "order_id",
        "order_date",
        "ship_date",
        "ship_mode",
        "customer_id",
        "product_id",
        "state",
        "segment",
        "sales",
        "quantity",
        "discount",
        "profit",
        "shipping_days",
        "order_year",
        "order_month",
        "order_month_name",
        "order_year_month",
        "order_quarter",
        "profit_margin_pct",
        "is_profitable",
    ]
    fact_orders = df[fact_cols].copy()
    db.write_dataframe(fact_orders, "fact_orders", if_exists="replace")

    # Create helpful indexes for fast analytical queries
    index_statements = [
        "CREATE INDEX IF NOT EXISTS idx_fact_order_date ON fact_orders(order_date);",
        "CREATE INDEX IF NOT EXISTS idx_fact_customer ON fact_orders(customer_id);",
        "CREATE INDEX IF NOT EXISTS idx_fact_product ON fact_orders(product_id);",
        "CREATE INDEX IF NOT EXISTS idx_fact_state ON fact_orders(state);",
        "CREATE INDEX IF NOT EXISTS idx_sales_orders_ym ON sales_orders(order_year_month);",
    ]
    for stmt in index_statements:
        db.execute_statement(stmt)

    # Create reusable SQL views if 02_advanced_sql.sql exists
    if VIEWS_SQL_PATH.exists():
        print(f"[*] Applying views from: {VIEWS_SQL_PATH}")
        raw_sql = VIEWS_SQL_PATH.read_text(encoding="utf-8")
        for chunk in raw_sql.split(";"):
            cleaned = "\n".join(
                l for l in chunk.splitlines() if not l.strip().startswith("--")
            ).strip()
            if cleaned.upper().startswith(("DROP VIEW", "CREATE VIEW")):
                db.execute_statement(cleaned)

    print("\n[+] Database setup complete! Objects in superstore_analytics.db:")
    print(db.get_table_row_counts().to_string(index=False))


if __name__ == "__main__":
    build_database()
