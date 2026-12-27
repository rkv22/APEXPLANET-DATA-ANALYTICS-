"""
Notebook Builder Script for Task 3: Data Visualization & Dashboarding.

Generates `task-3/notebooks/03_data_visualization_dashboarding.ipynb` covering:
- Matplotlib (Line, Bar, Scatter, Histogram)
- Seaborn (Heatmap, Pairplot, Boxen Plot)
- Plotly Interactive Charts (Monthly Trend, Bubble Matrix, Sunburst, US State Map)
- Exporting PNG and HTML artifacts
"""

import json
from pathlib import Path

TASK3_DIR = Path(__file__).resolve().parent.parent
NOTEBOOK_PATH = TASK3_DIR / "notebooks" / "03_data_visualization_dashboarding.ipynb"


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
            "# ApexPlanet Data Analytics — Task 3: Data Visualization & Dashboarding\n"
            "**Timeline:** 7 Days | **Dataset:** Superstore Sales (`superstore_bi_ready.csv`)  \n"
            "**Objective:** Build professional static, statistical, and interactive visualizations using **Matplotlib**, **Seaborn**, and **Plotly**, export them as **PNG/HTML**, and prepare a BI dashboard with **DAX measures**.\n\n"
            "---\n"
            "### Contents\n"
            "1. Setup & BI-Ready Dataset Overview\n"
            "2. Matplotlib Visualizations (Line, Bar, Scatter, Histogram)\n"
            "3. Seaborn Advanced Visualizations (Heatmap, Pairplot, Boxen)\n"
            "4. Plotly Interactive Visualizations (Trend, Bubble, Sunburst, US Choropleth Map)\n"
            "5. Export Verification (PNG & HTML) & Power BI / Tableau Dashboard Summary"
        ),
        md_cell("## 1. Setup & Load Cleaned BI Dataset"),
        code_cell(
            "from pathlib import Path\n"
            "import matplotlib.pyplot as plt\n"
            "import numpy as np\n"
            "import pandas as pd\n"
            "import plotly.express as px\n"
            "import plotly.graph_objects as go\n"
            "from plotly.subplots import make_subplots\n"
            "import seaborn as sns\n\n"
            "sns.set_theme(style='whitegrid')\n"
            "df = pd.read_csv('../data/superstore_bi_ready.csv')\n"
            "print(f'Dataset Shape: {df.shape}')\n"
            "df[['order_id', 'order_year_month', 'region', 'state_code', 'category', 'sub_category', 'sales', 'profit', 'discount_band', 'profit_status']].head()"
        ),
        md_cell(
            "## 2. Matplotlib Core Visualizations (Day 14)\n"
            "### 2.1 Line Plot — Monthly Sales & Profit Trajectory"
        ),
        code_cell(
            "monthly = df.groupby('order_year_month', as_index=False)[['sales', 'profit']].sum().sort_values('order_year_month')\n"
            "fig, ax = plt.subplots(figsize=(12, 4.5))\n"
            "ax.plot(monthly['order_year_month'], monthly['sales'], marker='o', color='#1d4ed8', linewidth=2, label='Sales ($)')\n"
            "ax.plot(monthly['order_year_month'], monthly['profit'], marker='s', color='#10b981', linewidth=2, label='Profit ($)')\n"
            "ax.fill_between(monthly['order_year_month'], monthly['sales'], monthly['profit'], color='#93c5fd', alpha=0.18)\n"
            "ax.set_title('Monthly Sales & Profit Trend (Matplotlib Line)', fontweight='bold')\n"
            "ax.set_ylabel('USD ($)')\n"
            "plt.xticks(rotation=45, ha='right')\n"
            "ax.legend()\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell("### 2.2 Bar Plot — Category Sales vs. Profit & Sub-Category Profitability"),
        code_cell(
            "fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))\n"
            "cat_df = df.groupby('category', as_index=False)[['sales', 'profit']].sum().sort_values('sales', ascending=False)\n"
            "x = np.arange(len(cat_df))\n"
            "w = 0.35\n"
            "ax1.bar(x - w/2, cat_df['sales'], width=w, label='Sales', color='#2563eb')\n"
            "ax1.bar(x + w/2, cat_df['profit'], width=w, label='Profit', color='#10b981')\n"
            "ax1.set_xticks(x)\n"
            "ax1.set_xticklabels(cat_df['category'])\n"
            "ax1.set_title('Category Sales vs. Profit (Grouped Bar)', fontweight='bold')\n"
            "ax1.legend()\n\n"
            "sub_df = df.groupby('sub_category', as_index=False)['profit'].sum().sort_values('profit')\n"
            "colors = ['#ef4444' if p < 0 else '#10b981' for p in sub_df['profit']]\n"
            "ax2.barh(sub_df['sub_category'], sub_df['profit'], color=colors)\n"
            "ax2.axvline(0, color='#334155', linestyle='--')\n"
            "ax2.set_title('Sub-Category Net Profit (Horizontal Bar)', fontweight='bold')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell("### 2.3 Scatter Plot — Sales vs. Profit by Category (Size = Quantity)"),
        code_cell(
            "fig, ax = plt.subplots(figsize=(10, 5))\n"
            "palette = {'Technology': '#2563eb', 'Office Supplies': '#10b981', 'Furniture': '#f59e0b'}\n"
            "for cat, grp in df.groupby('category'):\n"
            "    ax.scatter(grp['sales'], grp['profit'], s=grp['quantity']*10, alpha=0.55, color=palette[cat], label=cat)\n"
            "ax.axhline(0, color='#dc2626', linestyle='--', label='Break-Even')\n"
            "ax.set_title('Order Sales vs. Profit Scatter Plot', fontweight='bold')\n"
            "ax.set_xlabel('Sales ($)')\n"
            "ax.set_ylabel('Profit ($)')\n"
            "ax.legend()\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell("### 2.4 Histogram — Core Numerical Distributions"),
        code_cell(
            "fig, axes = plt.subplots(1, 3, figsize=(15, 4.2))\n"
            "for ax, (col, color, title) in zip(axes, [('sales', '#2563eb', 'Sales ($)'), ('profit', '#10b981', 'Profit ($)'), ('profit_margin_pct', '#8b5cf6', 'Margin (%)')]):\n"
            "    ax.hist(df[col], bins=25, color=color, alpha=0.8, edgecolor='white')\n"
            "    ax.axvline(df[col].mean(), color='#dc2626', linestyle='--', label=f'Mean: {df[col].mean():,.1f}')\n"
            "    ax.set_title(f'Histogram: {title}', fontweight='bold')\n"
            "    ax.legend()\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell(
            "## 3. Seaborn Advanced Visualizations (Day 14–15)\n"
            "### 3.1 Heatmap — Feature Correlations & Region-Category Margin Pivot"
        ),
        code_cell(
            "fig, axes = plt.subplots(1, 2, figsize=(14, 5))\n"
            "corr = df[['sales', 'quantity', 'discount', 'profit', 'shipping_days', 'profit_margin_pct']].corr()\n"
            "sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', vmin=-1, vmax=1, ax=axes[0])\n"
            "axes[0].set_title('Correlation Heatmap', fontweight='bold')\n\n"
            "pivot = df.pivot_table(index='region', columns='category', values='profit_margin_pct', aggfunc='mean')\n"
            "sns.heatmap(pivot, annot=True, fmt='.2f', cmap='YlGnBu', ax=axes[1])\n"
            "axes[1].set_title('Region x Category Avg Margin (%)', fontweight='bold')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell("### 3.2 Pairplot — Multivariate Feature Relationships"),
        code_cell(
            "sample_df = df[['sales', 'profit', 'discount', 'profit_margin_pct', 'category']].sample(n=1000, random_state=42)\n"
            "g = sns.pairplot(sample_df, hue='category', corner=True, diag_kind='kde', plot_kws={'alpha': 0.5, 's': 20}, palette='Set2')\n"
            "g.fig.suptitle('Seaborn Pairplot Across Categories', y=1.02, fontweight='bold')\n"
            "plt.show()"
        ),
        md_cell("### 3.3 Boxen Plot — Tail-Aware Profit Spread Across Sub-Categories & Discount Bands"),
        code_cell(
            "fig, axes = plt.subplots(1, 2, figsize=(15, 5))\n"
            "order_sub = df.groupby('sub_category')['profit'].median().sort_values(ascending=False).index\n"
            "sns.boxenplot(data=df, x='sub_category', y='profit', order=order_sub, color='#3b82f6', ax=axes[0])\n"
            "axes[0].axhline(0, color='#ef4444', linestyle='--')\n"
            "axes[0].tick_params(axis='x', rotation=45)\n"
            "axes[0].set_title('Boxen Plot: Profit by Sub-Category', fontweight='bold')\n\n"
            "band_order = ['0% (None)', '1%-10%', '11%-20%', '21%-30%', '>30% (Heavy)']\n"
            "sns.boxenplot(data=df, x='discount_band', y='profit_margin_pct', hue='discount_band', order=band_order, legend=False, palette='RdYlGn_r', ax=axes[1])\n"
            "axes[1].axhline(0, color='#0f172a', linestyle='--')\n"
            "axes[1].set_title('Boxen Plot: Profit Margin % by Discount Band', fontweight='bold')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell(
            "## 4. Plotly Interactive Visualizations (Day 15)\n"
            "All interactive Plotly charts are also exported to `exports/html/` and `exports/png/`."
        ),
        code_cell(
            "subcat = df.groupby(['category', 'sub_category'], as_index=False).agg(\n"
            "    total_sales=('sales', 'sum'), total_profit=('profit', 'sum'), total_units=('quantity', 'sum')\n"
            ")\n"
            "subcat['margin_pct'] = (subcat['total_profit'] / subcat['total_sales'] * 100).round(2)\n"
            "fig_bubble = px.scatter(\n"
            "    subcat, x='total_sales', y='total_profit', size='total_units', color='category',\n"
            "    hover_name='sub_category', text='sub_category', size_max=45,\n"
            "    title='Interactive Sub-Category Profitability Bubble Matrix'\n"
            ")\n"
            "fig_bubble.add_hline(y=0, line_dash='dash', line_color='#ef4444')\n"
            "fig_bubble.update_traces(textposition='top center')\n"
            "fig_bubble.show()"
        ),
        code_cell(
            "state_df = df.groupby(['state', 'state_code', 'region'], as_index=False).agg(\n"
            "    total_sales=('sales', 'sum'), total_profit=('profit', 'sum'), orders=('order_id', 'nunique')\n"
            ")\n"
            "fig_map = px.choropleth(\n"
            "    state_df, locations='state_code', locationmode='USA-states', color='total_profit',\n"
            "    scope='usa', hover_name='state', color_continuous_scale='Viridis',\n"
            "    title='Interactive US State Profitability Map'\n"
            ")\n"
            "fig_map.show()"
        ),
        md_cell("## 5. Verify Exported PNG & HTML Artifacts"),
        code_cell(
            "pngs = sorted(p.name for p in Path('../exports/png').glob('*.png'))\n"
            "htmls = sorted(p.name for p in Path('../exports/html').glob('*.html'))\n"
            "dashboards = sorted(p.name for p in Path('../dashboards').glob('*.html'))\n"
            "print(f'PNG exports ({len(pngs)}):', pngs)\n"
            "print(f'HTML exports ({len(htmls)}):', htmls)\n"
            "print(f'BI Dashboards ({len(dashboards)}):', dashboards)"
        ),
    ]

    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python (.venv)",
                "language": "python",
                "name": "apexplanet-venv",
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
    print(f"[+] Task 3 Notebook generated at {NOTEBOOK_PATH}")


if __name__ == "__main__":
    build_notebook()
