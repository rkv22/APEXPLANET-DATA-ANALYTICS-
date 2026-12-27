"""
BI Dataset Preparation Script for Task 3 (Power BI / Tableau & Python Visualizations).

Reads the cleaned dataset from Task 1 (`task-1/data/processed/superstore_sales_cleaned.csv`),
adds BI-friendly dimensions (US state codes for map charts, discount bands, profitability status),
and exports both CSV and multi-sheet Excel (.xlsx) files to `task-3/data/`.
"""

from pathlib import Path
import pandas as pd

SCRIPT_DIR = Path(__file__).resolve().parent
TASK3_DIR = SCRIPT_DIR.parent
REPO_ROOT = TASK3_DIR.parent

CLEANED_CSV = REPO_ROOT / "task-1" / "data" / "processed" / "superstore_sales_cleaned.csv"
OUT_CSV = TASK3_DIR / "data" / "superstore_bi_ready.csv"
OUT_XLSX = TASK3_DIR / "data" / "superstore_bi_ready.xlsx"

STATE_ABBREV = {
    "California": "CA",
    "Florida": "FL",
    "Illinois": "IL",
    "Michigan": "MI",
    "New York": "NY",
    "North Carolina": "NC",
    "Ohio": "OH",
    "Oregon": "OR",
    "Pennsylvania": "PA",
    "Texas": "TX",
    "Virginia": "VA",
    "Washington": "WA",
}


def prepare_bi_data() -> pd.DataFrame:
    if not CLEANED_CSV.exists():
        raise FileNotFoundError(f"Cleaned dataset not found: {CLEANED_CSV}")

    df = pd.read_csv(CLEANED_CSV)
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["ship_date"] = pd.to_datetime(df["ship_date"])

    # Add US 2-letter state codes for Choropleth / Map visuals
    df["state_code"] = df["state"].map(STATE_ABBREV).fillna("US")

    # Add BI-friendly categorical bands
    df["discount_band"] = pd.cut(
        df["discount"],
        bins=[-0.01, 0.0, 0.10, 0.20, 0.30, 1.0],
        labels=["0% (None)", "1%-10%", "11%-20%", "21%-30%", ">30% (Heavy)"],
    ).astype(str)

    df["profit_status"] = df["profit"].apply(
        lambda p: "Profitable" if p > 0 else ("Break-Even" if p == 0 else "Loss-Making")
    )

    # Save CSV
    OUT_CSV.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(OUT_CSV, index=False)

    # Save multi-sheet Excel workbook for Power BI / Tableau
    monthly_summary = (
        df.groupby(["order_year", "order_month", "order_year_month"], as_index=False)
        .agg(
            total_orders=("order_id", "nunique"),
            total_units=("quantity", "sum"),
            total_sales=("sales", "sum"),
            total_profit=("profit", "sum"),
            avg_discount=("discount", "mean"),
        )
        .sort_values("order_year_month")
    )
    monthly_summary["profit_margin_pct"] = (
        monthly_summary["total_profit"] / monthly_summary["total_sales"] * 100
    ).round(2)

    state_summary = (
        df.groupby(["region", "state", "state_code"], as_index=False)
        .agg(
            total_orders=("order_id", "nunique"),
            total_sales=("sales", "sum"),
            total_profit=("profit", "sum"),
            avg_discount=("discount", "mean"),
        )
        .sort_values("total_profit", ascending=False)
    )
    state_summary["profit_margin_pct"] = (
        state_summary["total_profit"] / state_summary["total_sales"] * 100
    ).round(2)

    with pd.ExcelWriter(OUT_XLSX, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Orders", index=False)
        monthly_summary.to_excel(writer, sheet_name="Monthly_Summary", index=False)
        state_summary.to_excel(writer, sheet_name="State_Summary", index=False)

    print(f"[+] BI-ready CSV saved: {OUT_CSV} ({df.shape})")
    print(f"[+] BI-ready Excel saved: {OUT_XLSX} (3 sheets: Orders, Monthly_Summary, State_Summary)")
    return df


if __name__ == "__main__":
    prepare_bi_data()
