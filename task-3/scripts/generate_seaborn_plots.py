"""
Day 14-15: Seaborn Advanced Visualization Suite (Heatmap, Pairplot, Boxen).

Exports high-resolution PNG figures to `task-3/exports/png/`.
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

SCRIPT_DIR = Path(__file__).resolve().parent
TASK3_DIR = SCRIPT_DIR.parent
DATA_CSV = TASK3_DIR / "data" / "superstore_bi_ready.csv"
PNG_DIR = TASK3_DIR / "exports" / "png"


def generate_seaborn_plots() -> None:
    PNG_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_CSV)
    sns.set_theme(style="whitegrid", context="notebook")

    # 1. HEATMAP: Correlation Matrix + Region x Category Profit Margin Pivot
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    num_cols = ["sales", "quantity", "discount", "profit", "shipping_days", "profit_margin_pct"]
    corr = df[num_cols].corr()
    sns.heatmap(
        corr,
        annot=True,
        fmt=".2f",
        cmap="coolwarm",
        vmin=-1,
        vmax=1,
        linewidths=0.6,
        ax=axes[0],
    )
    axes[0].set_title("Seaborn Heatmap: Numeric Feature Correlations", fontsize=12.5, fontweight="bold")

    pivot_margin = df.pivot_table(
        index="region", columns="category", values="profit_margin_pct", aggfunc="mean"
    )
    sns.heatmap(
        pivot_margin,
        annot=True,
        fmt=".2f",
        cmap="YlGnBu",
        linewidths=0.6,
        cbar_kws={"label": "Avg Profit Margin (%)"},
        ax=axes[1],
    )
    axes[1].set_title("Seaborn Pivot Heatmap: Avg Margin (%) by Region & Category", fontsize=12.5, fontweight="bold")

    plt.tight_layout()
    plt.savefig(PNG_DIR / "sns_01_heatmap_correlation_and_region_cat.png", dpi=300)
    plt.close()

    # 2. PAIRPLOT: Multivariate Relationships Colored by Category
    sample_df = df[["sales", "profit", "discount", "quantity", "profit_margin_pct", "category"]].sample(
        n=min(1200, len(df)), random_state=42
    )
    pair_grid = sns.pairplot(
        sample_df,
        hue="category",
        diag_kind="kde",
        corner=True,
        plot_kws={"alpha": 0.5, "s": 22},
        palette="Set2",
    )
    pair_grid.fig.suptitle(
        "Seaborn Pairplot: Multivariate Relationships Across Categories (Sample n=1,200)",
        y=1.02,
        fontsize=13.5,
        fontweight="bold",
    )
    pair_grid.savefig(PNG_DIR / "sns_02_pairplot_metrics.png", dpi=250, bbox_inches="tight")
    plt.close("all")

    # 3. BOXEN PLOT: Tail-aware Profit Distributions across Sub-Categories & Discount Bands
    fig, axes = plt.subplots(2, 1, figsize=(13, 11))

    order_sub = df.groupby("sub_category")["profit"].median().sort_values(ascending=False).index
    sns.boxenplot(
        data=df,
        x="sub_category",
        y="profit",
        hue="category",
        order=order_sub,
        dodge=False,
        palette="Set1",
        ax=axes[0],
    )
    axes[0].axhline(0, color="#0f172a", linestyle="--", linewidth=1)
    axes[0].set_title("Seaborn Boxen Plot: Order Profit Distribution by Sub-Category", fontsize=12.5, fontweight="bold")
    axes[0].set_xlabel("Sub-Category (Sorted by Median Profit)")
    axes[0].set_ylabel("Order Profit ($)")
    axes[0].tick_params(axis="x", rotation=35)
    axes[0].legend(title="Category", loc="upper right")

    band_order = ["0% (None)", "1%-10%", "11%-20%", "21%-30%", ">30% (Heavy)"]
    sns.boxenplot(
        data=df,
        x="discount_band",
        y="profit_margin_pct",
        hue="discount_band",
        order=band_order,
        legend=False,
        palette="RdYlGn_r",
        ax=axes[1],
    )
    axes[1].axhline(0, color="#0f172a", linestyle="--", linewidth=1)
    axes[1].set_title("Seaborn Boxen Plot: Profit Margin (%) Tail Spread Across Discount Bands", fontsize=12.5, fontweight="bold")
    axes[1].set_xlabel("Discount Band")
    axes[1].set_ylabel("Profit Margin (%)")

    plt.tight_layout()
    plt.savefig(PNG_DIR / "sns_03_boxen_profit_by_subcategory.png", dpi=300)
    plt.close()

    print(f"[+] Saved 3 Seaborn PNG charts to {PNG_DIR}")


if __name__ == "__main__":
    generate_seaborn_plots()
