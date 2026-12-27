"""
SQL Query Runner & Visual Report Generator for Task 2.

Executes all fundamental, advanced, and 10 business SQL queries via DatabaseManager,
generates analytical charts from SQL results, and writes an executive SQL Insights Report.
"""

from pathlib import Path
import sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

SCRIPT_DIR = Path(__file__).resolve().parent
TASK2_DIR = SCRIPT_DIR.parent
SQL_DIR = TASK2_DIR / "sql"
REPORTS_DIR = TASK2_DIR / "reports"

sys.path.insert(0, str(SCRIPT_DIR))
from db_utils import get_db_manager


def generate_sql_charts(results: dict[str, pd.DataFrame]) -> None:
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # 1. Top 5 Products by Sales
    top5 = results["q01_top_5_products_by_sales"].sort_values("total_sales", ascending=True)
    fig, ax = plt.subplots(figsize=(10, 5))
    bars = ax.barh(top5["product_name"], top5["total_sales"], color="#2563eb")
    ax.set_title("Top 5 Products by Total Sales Revenue (SQL Query Q1)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Total Sales ($)")
    for bar, profit in zip(bars, top5["total_profit"]):
        w = bar.get_width()
        ax.text(w + 150, bar.get_y() + bar.get_height() / 2, f"${w:,.0f} (Profit: ${profit:,.0f})",
                va="center", fontsize=9)
    ax.set_xlim(0, top5["total_sales"].max() * 1.28)
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "top_5_products_sales.png", dpi=300)
    plt.close()

    # 2. Monthly Sales Trend & MoM Growth
    monthly = results["q02_monthly_sales_trend_mom"].copy()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(13, 8), sharex=True, gridspec_kw={"height_ratios": [2, 1]})
    ax1.plot(monthly["order_year_month"], monthly["total_sales"], marker="o", color="#1d4ed8", linewidth=2, label="Total Sales ($)")
    ax1.plot(monthly["order_year_month"], monthly["total_profit"], marker="s", color="#10b981", linewidth=2, label="Total Profit ($)")
    ax1.set_title("Monthly Sales & Profit Trend with MoM Growth % (SQL Query Q2)", fontsize=13, fontweight="bold")
    ax1.set_ylabel("Amount ($)")
    ax1.legend()

    mom_vals = monthly["mom_sales_growth_pct"].fillna(0)
    bar_colors = ["#10b981" if v >= 0 else "#ef4444" for v in mom_vals]
    ax2.bar(monthly["order_year_month"], mom_vals, color=bar_colors)
    ax2.axhline(0, color="#334155", linewidth=0.8)
    ax2.set_ylabel("MoM Growth (%)")
    ax2.set_xlabel("Year-Month")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "monthly_sales_growth.png", dpi=300)
    plt.close()

    # 3. Customer Segmentation by Spend Tier
    seg = results["q03_customer_spend_segmentation"].copy()
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    sns.barplot(data=seg, x="spend_tier", y="tier_total_sales", hue="spend_tier", palette="viridis", legend=False, ax=axes[0])
    axes[0].set_title("Total Revenue by Customer Spend Tier (SQL Query Q3)", fontsize=12, fontweight="bold")
    axes[0].set_xlabel("Spend Tier")
    axes[0].set_ylabel("Total Sales ($)")
    axes[0].tick_params(axis="x", rotation=15)

    axes[1].pie(
        seg["customer_count"],
        labels=[f"{t}\n({c} customers)" for t, c in zip(seg["spend_tier"], seg["customer_count"])],
        autopct="%1.1f%%",
        startangle=140,
        colors=["#2563eb", "#0ea5e9", "#10b981", "#f59e0b"],
    )
    axes[1].set_title("Customer Distribution Across Spend Tiers", fontsize=12, fontweight="bold")
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "customer_spend_segmentation.png", dpi=300)
    plt.close()

    print(f"[+] Charts saved to {REPORTS_DIR}")


def df_to_markdown(df: pd.DataFrame) -> str:
    """Format a DataFrame as a GitHub-flavored Markdown table without extra dependencies."""
    headers = [str(col) for col in df.columns]
    header_row = "| " + " | ".join(headers) + " |"
    sep_row = "| " + " | ".join(["---"] * len(headers)) + " |"
    body_rows = []
    for _, row in df.iterrows():
        cells = []
        for val in row:
            if isinstance(val, float) and pd.notna(val):
                cells.append(f"{val:,.2f}")
            elif pd.isna(val):
                cells.append("—")
            else:
                cells.append(str(val))
        body_rows.append("| " + " | ".join(cells) + " |")
    return "\n".join([header_row, sep_row, *body_rows])


def write_insights_report(results: dict[str, pd.DataFrame]) -> None:
    top_product = results["q01_top_5_products_by_sales"].iloc[0]
    top_region = results["q06_regional_performance_share"].iloc[0]
    top_state = results["q10_state_profit_ranking"].iloc[0]
    zero_disc = results["q05_discount_impact_analysis"].iloc[0]
    heavy_disc = results["q05_discount_impact_analysis"].iloc[-1]

    lines = [
        "# Task 2: SQL Data Extraction & Business Insights Report",
        "",
        "**Organization:** ApexPlanet  ",
        "**Database:** `task-2/data/superstore_analytics.db` (SQLite + SQLAlchemy)  ",
        "**Dataset Scope:** 5,000 sales orders, 700 customers, 3,006 products, 12 states across 4 US regions (2023-01 to 2024-11).",
        "",
        "---",
        "",
        "## Executive Highlights from SQL Queries",
        "",
        f"1. **Top Revenue Product (Q1):** `{top_product['product_name']}` ({top_product['category']}) generated **${top_product['total_sales']:,.2f}** in sales with **${top_product['total_profit']:,.2f}** profit.",
        f"2. **Discount Threshold Discovery (Q5):** Orders with **{zero_disc['discount_bracket']}** achieved a **{zero_disc['avg_margin_pct']:.2f}%** average margin and **0.00%** loss rate, whereas **{heavy_disc['discount_bracket']}** yielded **{heavy_disc['avg_margin_pct']:.2f}%** average margin and **{heavy_disc['loss_order_rate_pct']:.2f}%** loss-making orders.",
        f"3. **Leading Region (Q6):** **{top_region['region']}** led total revenue at **${top_region['total_sales']:,.2f}** ({top_region['revenue_share_pct']:.2f}% share) and **${top_region['total_profit']:,.2f}** net profit.",
        f"4. **Most Profitable State (Q10):** **{top_state['state']}** ({top_state['region']}) ranked #1 with **${top_state['total_profit']:,.2f}** net profit and a **{top_state['profit_margin_pct']:.2f}%** margin.",
        "",
        "---",
        "",
        "## Business Question SQL Outputs",
        "",
    ]

    titles = {
        "q01_top_5_products_by_sales": "Q1: Top 5 Products by Sales Revenue",
        "q02_monthly_sales_trend_mom": "Q2: Monthly Sales Trend & MoM Growth (%)",
        "q03_customer_spend_segmentation": "Q3: Customer Segmentation by Spend Tier",
        "q04_category_subcategory_profitability": "Q4: Category & Sub-Category Profitability",
        "q05_discount_impact_analysis": "Q5: Discount Bracket Impact on Profitability",
        "q06_regional_performance_share": "Q6: Regional Revenue Share & Profit Ranking",
        "q07_ship_mode_efficiency": "Q7: Shipping Mode Efficiency & Margins",
        "q08_top_customer_per_region": "Q8: #1 Highest-Spending Customer per Region",
        "q09_quarterly_performance_comparison": "Q9: Quarterly Performance & QoQ Sales Change",
        "q10_state_profit_ranking": "Q10: State Profitability Ranking",
    }

    for key, title in titles.items():
        df = results[key]
        lines.append(f"### {title}")
        lines.append("")
        lines.append(df_to_markdown(df))
        lines.append("")

    report_path = REPORTS_DIR / "SQL_Insights_Report.md"
    report_path.write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] Report written to {report_path}")


def main() -> None:
    db = get_db_manager()
    print(f"[*] Connected to {db.db_url}")

    # Verify fundamentals & advanced SQL queries run cleanly
    for sql_file in ["01_sql_fundamentals.sql", "02_advanced_sql.sql"]:
        queries = db.load_named_queries(SQL_DIR / sql_file)
        for qname, sql in queries.items():
            df = db.query_df(sql)
            print(f"  [OK] {sql_file} -> {qname}: {len(df)} rows")

    # Run all 10 business questions
    biz_queries = db.load_named_queries(SQL_DIR / "03_business_questions.sql")
    biz_results: dict[str, pd.DataFrame] = {}
    for qname, sql in biz_queries.items():
        df = db.query_df(sql)
        biz_results[qname] = df
        print(f"  [OK] 03_business_questions.sql -> {qname}: {len(df)} rows")

    generate_sql_charts(biz_results)
    write_insights_report(biz_results)


if __name__ == "__main__":
    main()
