"""
Day 15: Interactive Plotly Visualization Suite.

Creates 4 interactive Plotly charts and exports them as HTML (`task-3/exports/html/`)
and static PNG (`task-3/exports/png/` when Kaleido is available).
"""

from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

SCRIPT_DIR = Path(__file__).resolve().parent
TASK3_DIR = SCRIPT_DIR.parent
DATA_CSV = TASK3_DIR / "data" / "superstore_bi_ready.csv"
HTML_DIR = TASK3_DIR / "exports" / "html"
PNG_DIR = TASK3_DIR / "exports" / "png"


def save_plotly(fig: go.Figure, stem: str, width: int = 1100, height: int = 620) -> None:
    html_path = HTML_DIR / f"{stem}.html"
    fig.write_html(str(html_path), include_plotlyjs="cdn")
    print(f"  [+] Exported HTML: {html_path.name}")

    png_path = PNG_DIR / f"{stem}.png"
    try:
        fig.write_image(str(png_path), width=width, height=height, scale=2)
        print(f"  [+] Exported PNG : {png_path.name}")
    except Exception as exc:
        print(f"  [!] PNG export skipped for {stem} ({exc})")


def generate_plotly_charts() -> None:
    HTML_DIR.mkdir(parents=True, exist_ok=True)
    PNG_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_CSV)

    # 1. Interactive Monthly Sales, Profit & Margin Trend
    monthly = (
        df.groupby("order_year_month", as_index=False)
        .agg(total_sales=("sales", "sum"), total_profit=("profit", "sum"), total_orders=("order_id", "nunique"))
        .sort_values("order_year_month")
    )
    monthly["profit_margin_pct"] = (monthly["total_profit"] / monthly["total_sales"] * 100).round(2)

    fig1 = make_subplots(specs=[[{"secondary_y": True}]])
    fig1.add_trace(
        go.Scatter(
            x=monthly["order_year_month"],
            y=monthly["total_sales"],
            name="Monthly Sales ($)",
            mode="lines+markers",
            line=dict(color="#2563eb", width=3),
            fill="tozeroy",
            fillcolor="rgba(37, 99, 235, 0.12)",
        ),
        secondary_y=False,
    )
    fig1.add_trace(
        go.Scatter(
            x=monthly["order_year_month"],
            y=monthly["total_profit"],
            name="Monthly Profit ($)",
            mode="lines+markers",
            line=dict(color="#10b981", width=2.5),
        ),
        secondary_y=False,
    )
    fig1.add_trace(
        go.Scatter(
            x=monthly["order_year_month"],
            y=monthly["profit_margin_pct"],
            name="Profit Margin (%)",
            mode="lines+markers",
            line=dict(color="#f59e0b", width=2, dash="dot"),
        ),
        secondary_y=True,
    )
    fig1.update_layout(
        title="Interactive Monthly Sales, Profit & Margin Trend",
        template="plotly_white",
        hovermode="x unified",
        xaxis_title="Order Year-Month",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    fig1.update_yaxes(title_text="Amount ($)", secondary_y=False)
    fig1.update_yaxes(title_text="Profit Margin (%)", secondary_y=True)
    save_plotly(fig1, "plotly_01_monthly_trend")

    # 2. Interactive Sub-Category Bubble Plot (Sales vs Profit, Size=Units, Color=Category)
    subcat = (
        df.groupby(["category", "sub_category"], as_index=False)
        .agg(
            total_sales=("sales", "sum"),
            total_profit=("profit", "sum"),
            total_units=("quantity", "sum"),
            avg_discount=("discount", "mean"),
        )
    )
    subcat["profit_margin_pct"] = (subcat["total_profit"] / subcat["total_sales"] * 100).round(2)
    subcat["avg_discount_pct"] = (subcat["avg_discount"] * 100).round(2)

    fig2 = px.scatter(
        subcat,
        x="total_sales",
        y="total_profit",
        size="total_units",
        color="category",
        hover_name="sub_category",
        hover_data={
            "total_sales": ":$,.2f",
            "total_profit": ":$,.2f",
            "profit_margin_pct": ":.2f",
            "avg_discount_pct": ":.2f",
            "total_units": ":,",
        },
        text="sub_category",
        title="Sub-Category Profitability Bubble Matrix (Sales vs. Profit)",
        template="plotly_white",
        size_max=48,
    )
    fig2.add_hline(y=0, line_dash="dash", line_color="#ef4444", annotation_text="Break-Even Line")
    fig2.update_traces(textposition="top center")
    save_plotly(fig2, "plotly_02_sales_profit_bubble")

    # 3. Interactive Hierarchy Sunburst (Region -> Category -> Sub-Category)
    hier = (
        df.groupby(["region", "category", "sub_category"], as_index=False)
        .agg(total_sales=("sales", "sum"), total_profit=("profit", "sum"))
    )
    hier["profit_margin_pct"] = (hier["total_profit"] / hier["total_sales"] * 100).round(2)

    fig3 = px.sunburst(
        hier,
        path=["region", "category", "sub_category"],
        values="total_sales",
        color="profit_margin_pct",
        color_continuous_scale="RdYlGn",
        color_continuous_midpoint=8,
        title="Interactive Revenue Sunburst (Region > Category > Sub-Category, Colored by Margin %)",
        hover_data={"total_sales": ":$,.0f", "total_profit": ":$,.0f", "profit_margin_pct": ":.2f"},
    )
    fig3.update_layout(margin=dict(t=60, l=20, r=20, b=20))
    save_plotly(fig3, "plotly_03_category_sunburst", width=900, height=700)

    # 4. Interactive US State Choropleth Map
    state_df = (
        df.groupby(["state", "state_code", "region"], as_index=False)
        .agg(
            total_sales=("sales", "sum"),
            total_profit=("profit", "sum"),
            total_orders=("order_id", "nunique"),
        )
    )
    state_df["profit_margin_pct"] = (state_df["total_profit"] / state_df["total_sales"] * 100).round(2)

    fig4 = px.choropleth(
        state_df,
        locations="state_code",
        locationmode="USA-states",
        color="total_profit",
        scope="usa",
        hover_name="state",
        hover_data={
            "region": True,
            "total_sales": ":$,.0f",
            "total_profit": ":$,.0f",
            "profit_margin_pct": ":.2f",
            "total_orders": ":,",
            "state_code": False,
        },
        color_continuous_scale="Viridis",
        title="US State Profitability Map (Interactive Choropleth)",
    )
    fig4.update_layout(geo=dict(bgcolor="rgba(0,0,0,0)"), margin=dict(t=60, l=10, r=10, b=10))
    save_plotly(fig4, "plotly_04_us_state_map")

    print("[+] Plotly export suite completed!")


if __name__ == "__main__":
    generate_plotly_charts()
