"""
Task 5 (Day 28-29): Automated End-to-End Data Analytics Pipeline.

Steps:
1. Loads raw Superstore sales data (`task-1/data/raw/superstore_sales.csv`)
2. Cleans & validates records (missing values, duplicates, datetime parsing, derived KPIs)
3. Saves processed dataset (`task-5/output/processed_superstore.csv`)
4. Calculates executive, category, regional, monthly, and discount-band KPIs
5. Exports a formatted multi-sheet Excel report (`task-5/output/ApexPlanet_Automated_KPI_Report.xlsx`)
   and JSON summary (`task-5/output/kpi_summary.json`)
"""

from datetime import datetime, timezone
import json
from pathlib import Path

import numpy as np
import openpyxl
from openpyxl.styles import Font, PatternFill
import pandas as pd

SCRIPT_DIR = Path(__file__).resolve().parent
TASK5_DIR = SCRIPT_DIR.parent
REPO_ROOT = TASK5_DIR.parent

RAW_CSV = REPO_ROOT / "task-1" / "data" / "raw" / "superstore_sales.csv"
OUTPUT_DIR = TASK5_DIR / "output"
PROCESSED_CSV = OUTPUT_DIR / "processed_superstore.csv"
EXCEL_REPORT = OUTPUT_DIR / "ApexPlanet_Automated_KPI_Report.xlsx"
KPI_JSON = OUTPUT_DIR / "kpi_summary.json"


def load_raw_data(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(f"Raw dataset not found: {path}")
    try:
        return pd.read_csv(path, encoding="utf-8")
    except UnicodeDecodeError:
        return pd.read_csv(path, encoding="windows-1252")


def clean_and_engineer(df_raw: pd.DataFrame) -> pd.DataFrame:
    df = df_raw.copy()
    df.columns = (
        df.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_")
        .str.replace("-", "_")
    )

    if "postal_code" in df.columns:
        df["postal_code"] = df["postal_code"].fillna("Unknown").astype(str)

    df = df.drop_duplicates().copy()
    df["order_date"] = pd.to_datetime(df["order_date"], format="mixed", errors="coerce")
    df["ship_date"] = pd.to_datetime(df["ship_date"], format="mixed", errors="coerce")
    df = df.dropna(subset=["order_date", "ship_date", "sales", "profit"]).copy()

    df["shipping_days"] = (df["ship_date"] - df["order_date"]).dt.days
    df["order_year"] = df["order_date"].dt.year
    df["order_month"] = df["order_date"].dt.month
    df["order_year_month"] = df["order_date"].dt.to_period("M").astype(str)
    df["order_quarter"] = df["order_date"].dt.to_period("Q").astype(str)
    df["profit_margin_pct"] = np.where(
        df["sales"] > 0, (df["profit"] / df["sales"]) * 100, 0.0
    ).round(2)
    df["is_profitable"] = df["profit"] > 0
    df["discount_band"] = pd.cut(
        df["discount"],
        bins=[-0.01, 0.0, 0.10, 0.20, 0.30, 1.0],
        labels=["0% (None)", "1%-10%", "11%-20%", "21%-30%", ">30% (Heavy)"],
    ).astype(str)
    return df


def compute_kpis(df: pd.DataFrame) -> dict:
    total_sales = float(df["sales"].sum())
    total_profit = float(df["profit"].sum())
    total_orders = int(df["order_id"].nunique())
    unique_customers = int(df["customer_id"].nunique())
    loss_orders = int((df["profit"] < 0).sum())

    executive_kpis = pd.DataFrame([
        {"Metric": "Run Timestamp (UTC)", "Value": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")},
        {"Metric": "Total Orders", "Value": total_orders},
        {"Metric": "Unique Customers", "Value": unique_customers},
        {"Metric": "Total Units Sold", "Value": int(df["quantity"].sum())},
        {"Metric": "Total Sales ($)", "Value": round(total_sales, 2)},
        {"Metric": "Total Profit ($)", "Value": round(total_profit, 2)},
        {"Metric": "Profit Margin (%)", "Value": round(total_profit / total_sales * 100, 2)},
        {"Metric": "Average Order Value ($)", "Value": round(total_sales / total_orders, 2)},
        {"Metric": "Average Discount (%)", "Value": round(float(df["discount"].mean() * 100), 2)},
        {"Metric": "Loss-Making Orders", "Value": loss_orders},
        {"Metric": "Loss Order Rate (%)", "Value": round(loss_orders / len(df) * 100, 2)},
    ])

    category_kpis = (
        df.groupby("category", as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            units=("quantity", "sum"),
            sales=("sales", "sum"),
            profit=("profit", "sum"),
            avg_discount_pct=("discount", lambda s: round(float(s.mean() * 100), 2)),
        )
        .sort_values("sales", ascending=False)
    )
    category_kpis["margin_pct"] = (category_kpis["profit"] / category_kpis["sales"] * 100).round(2)

    regional_kpis = (
        df.groupby("region", as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            customers=("customer_id", "nunique"),
            sales=("sales", "sum"),
            profit=("profit", "sum"),
        )
        .sort_values("profit", ascending=False)
    )
    regional_kpis["margin_pct"] = (regional_kpis["profit"] / regional_kpis["sales"] * 100).round(2)

    monthly_kpis = (
        df.groupby("order_year_month", as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            sales=("sales", "sum"),
            profit=("profit", "sum"),
        )
        .sort_values("order_year_month")
    )
    monthly_kpis["margin_pct"] = (monthly_kpis["profit"] / monthly_kpis["sales"] * 100).round(2)

    discount_kpis = (
        df.groupby("discount_band", as_index=False)
        .agg(
            orders=("order_id", "nunique"),
            sales=("sales", "sum"),
            profit=("profit", "sum"),
            loss_orders=("profit", lambda s: int((s < 0).sum())),
        )
    )
    discount_kpis["margin_pct"] = (discount_kpis["profit"] / discount_kpis["sales"] * 100).round(2)
    discount_kpis["loss_rate_pct"] = (discount_kpis["loss_orders"] / discount_kpis["orders"] * 100).round(2)

    return {
        "executive_kpis": executive_kpis,
        "category_kpis": category_kpis,
        "regional_kpis": regional_kpis,
        "monthly_kpis": monthly_kpis,
        "discount_kpis": discount_kpis,
        "summary_dict": {
            "run_timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "total_orders": total_orders,
            "unique_customers": unique_customers,
            "total_sales": round(total_sales, 2),
            "total_profit": round(total_profit, 2),
            "profit_margin_pct": round(total_profit / total_sales * 100, 2),
            "loss_orders": loss_orders,
            "loss_order_rate_pct": round(loss_orders / len(df) * 100, 2),
        },
    }


def style_excel_workbook(xlsx_path: Path) -> None:
    wb = openpyxl.load_workbook(xlsx_path)
    header_fill = PatternFill(start_color="1E3A8A", end_color="1E3A8A", fill_type="solid")
    header_font = Font(color="FFFFFF", bold=True)

    for ws in wb.worksheets:
        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
        for col in ws.columns:
            max_len = max((len(str(c.value or "")) for c in col), default=10)
            ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 34)
        ws.freeze_panes = "A2"

    wb.save(xlsx_path)


def run_pipeline() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    print(f"[*] Loading raw data from: {RAW_CSV}")
    df_raw = load_raw_data(RAW_CSV)
    print(f"[*] Raw records: {len(df_raw):,}")

    df_clean = clean_and_engineer(df_raw)
    df_clean.to_csv(PROCESSED_CSV, index=False)
    print(f"[+] Processed CSV saved: {PROCESSED_CSV} ({len(df_clean):,} rows)")

    kpis = compute_kpis(df_clean)
    with pd.ExcelWriter(EXCEL_REPORT, engine="openpyxl") as writer:
        kpis["executive_kpis"].to_excel(writer, sheet_name="Executive_KPIs", index=False)
        kpis["category_kpis"].to_excel(writer, sheet_name="Category_Performance", index=False)
        kpis["regional_kpis"].to_excel(writer, sheet_name="Regional_Performance", index=False)
        kpis["monthly_kpis"].to_excel(writer, sheet_name="Monthly_Trend", index=False)
        kpis["discount_kpis"].to_excel(writer, sheet_name="Discount_Impact", index=False)

    style_excel_workbook(EXCEL_REPORT)
    print(f"[+] Automated Excel report saved: {EXCEL_REPORT}")

    KPI_JSON.write_text(json.dumps(kpis["summary_dict"], indent=2), encoding="utf-8")
    print(f"[+] JSON summary saved: {KPI_JSON}")
    print("[+] Automated pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()
