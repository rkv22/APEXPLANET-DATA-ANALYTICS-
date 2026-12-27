"""
Day 14: Matplotlib Visualization Suite (Line, Bar, Scatter, Histogram).

Exports publication-quality PNG charts to `task-3/exports/png/`.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

SCRIPT_DIR = Path(__file__).resolve().parent
TASK3_DIR = SCRIPT_DIR.parent
DATA_CSV = TASK3_DIR / "data" / "superstore_bi_ready.csv"
PNG_DIR = TASK3_DIR / "exports" / "png"


def generate_matplotlib_plots() -> None:
    PNG_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_CSV)

    plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
    plt.rcParams.update({"font.size": 10, "axes.edgecolor": "#cbd5e1"})

    # 1. LINE PLOT: Monthly Sales & Profit Trend
    monthly = (
        df.groupby("order_year_month", as_index=False)[["sales", "profit"]]
        .sum()
        .sort_values("order_year_month")
    )
    fig, ax = plt.subplots(figsize=(13, 5))
    ax.plot(monthly["order_year_month"], monthly["sales"], marker="o", linewidth=2.2, color="#1d4ed8", label="Monthly Sales ($)")
    ax.plot(monthly["order_year_month"], monthly["profit"], marker="s", linewidth=2.2, color="#10b981", label="Monthly Profit ($)")
    ax.fill_between(monthly["order_year_month"], monthly["sales"], monthly["profit"], color="#93c5fd", alpha=0.18)

    peak_idx = monthly["sales"].idxmax()
    peak_row = monthly.loc[peak_idx]
    ax.annotate(
        f"Peak: {peak_row['order_year_month']}\n(${peak_row['sales']:,.0f})",
        xy=(peak_row["order_year_month"], peak_row["sales"]),
        xytext=(15, 10),
        textcoords="offset points",
        arrowprops=dict(arrowstyle="->", color="#1e3a8a"),
        fontsize=9,
        fontweight="bold",
        color="#1e3a8a",
    )

    ax.set_title("Matplotlib Line Plot: Monthly Sales & Profit Trajectory", fontsize=14, fontweight="bold")
    ax.set_xlabel("Order Year-Month")
    ax.set_ylabel("USD ($)")
    plt.xticks(rotation=45, ha="right")
    ax.legend(frameon=True)
    plt.tight_layout()
    plt.savefig(PNG_DIR / "mpl_01_line_monthly_trend.png", dpi=300)
    plt.close()

    # 2. BAR PLOT: Category Sales vs Profit & Regional Profit
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))

    cat_df = df.groupby("category", as_index=False)[["sales", "profit"]].sum().sort_values("sales", ascending=False)
    x = np.arange(len(cat_df))
    w = 0.36
    b1 = ax1.bar(x - w / 2, cat_df["sales"], width=w, color="#2563eb", label="Total Sales")
    b2 = ax1.bar(x + w / 2, cat_df["profit"], width=w, color="#10b981", label="Total Profit")
    ax1.set_xticks(x)
    ax1.set_xticklabels(cat_df["category"])
    ax1.set_title("Category Sales vs. Profit (Grouped Bar)", fontsize=12, fontweight="bold")
    ax1.set_ylabel("USD ($)")
    ax1.legend()
    for rect in list(b1) + list(b2):
        h = rect.get_height()
        ax1.annotate(f"${h/1e3:,.0f}k", xy=(rect.get_x() + rect.get_width() / 2, h),
                     xytext=(0, 3), textcoords="offset points", ha="center", fontsize=8.5)

    sub_df = df.groupby("sub_category", as_index=False)["profit"].sum().sort_values("profit", ascending=True)
    colors = ["#ef4444" if p < 0 else "#10b981" for p in sub_df["profit"]]
    ax2.barh(sub_df["sub_category"], sub_df["profit"], color=colors)
    ax2.axvline(0, color="#334155", linewidth=0.9, linestyle="--")
    ax2.set_title("Sub-Category Net Profit (Horizontal Bar)", fontsize=12, fontweight="bold")
    ax2.set_xlabel("Total Profit ($)")
    plt.tight_layout()
    plt.savefig(PNG_DIR / "mpl_02_bar_category_performance.png", dpi=300)
    plt.close()

    # 3. SCATTER PLOT: Sales vs Profit colored by Category & Discount Effect
    fig, ax = plt.subplots(figsize=(11, 6))
    palette = {"Technology": "#2563eb", "Office Supplies": "#10b981", "Furniture": "#f59e0b"}
    for cat, grp in df.groupby("category"):
        ax.scatter(
            grp["sales"],
            grp["profit"],
            s=grp["quantity"] * 12,
            alpha=0.55,
            color=palette[cat],
            edgecolors="white",
            linewidth=0.4,
            label=cat,
        )
    ax.axhline(0, color="#dc2626", linestyle="--", linewidth=1.2, label="Break-Even ($0 Profit)")
    ax.set_title("Matplotlib Scatter Plot: Order Sales vs. Profit (Bubble Size = Quantity)", fontsize=13, fontweight="bold")
    ax.set_xlabel("Order Sales ($)")
    ax.set_ylabel("Order Profit ($)")
    ax.legend(title="Category", frameon=True)
    plt.tight_layout()
    plt.savefig(PNG_DIR / "mpl_03_scatter_sales_vs_profit.png", dpi=300)
    plt.close()

    # 4. HISTOGRAM: Univariate Distributions with Mean & Median Markers
    fig, axes = plt.subplots(2, 2, figsize=(13, 9))
    specs = [
        ("sales", "Order Sales ($)", "#2563eb", 30),
        ("profit", "Order Profit ($)", "#10b981", 30),
        ("profit_margin_pct", "Profit Margin (%)", "#8b5cf6", 25),
        ("shipping_days", "Shipping Duration (Days)", "#f59e0b", 6),
    ]
    for ax, (col, title, color, bins) in zip(axes.flat, specs):
        series = df[col].dropna()
        ax.hist(series, bins=bins, color=color, alpha=0.78, edgecolor="white")
        mean_v, med_v = series.mean(), series.median()
        ax.axvline(mean_v, color="#dc2626", linestyle="--", linewidth=1.5, label=f"Mean: {mean_v:,.2f}")
        ax.axvline(med_v, color="#0f172a", linestyle=":", linewidth=1.5, label=f"Median: {med_v:,.2f}")
        ax.set_title(f"Histogram: {title}", fontsize=11.5, fontweight="bold")
        ax.set_xlabel(title)
        ax.set_ylabel("Order Count")
        ax.legend(fontsize=8.5)

    plt.suptitle("Matplotlib Histograms: Core Numerical Distributions", fontsize=14, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(PNG_DIR / "mpl_04_histogram_distributions.png", dpi=300, bbox_inches="tight")
    plt.close()

    print(f"[+] Saved 4 Matplotlib PNG charts to {PNG_DIR}")


if __name__ == "__main__":
    generate_matplotlib_plots()
