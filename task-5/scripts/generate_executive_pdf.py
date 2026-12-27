"""
Task 5 (Day 27): Branded 2-Page Executive Summary PDF Report Generator.

Creates:
1. `task-5/reports/dashboard_snapshot.png` — high-resolution visual snapshot of the executive KPIs & charts
2. `task-5/reports/ApexPlanet_Final_Executive_Report.pdf` — strictly 2-page branded PDF containing:
   - Page 1: ApexPlanet company branding, Executive Summary, KPI strip, Dashboard Snapshot & Insights 1–3
   - Page 2: Top Insights 4–5 with visuals (Clustering & ML), 3 Strategic Recommendations & Pipeline Overview
"""

import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

SCRIPT_DIR = Path(__file__).resolve().parent
TASK5_DIR = SCRIPT_DIR.parent
REPO_ROOT = TASK5_DIR.parent

DATA_CSV = REPO_ROOT / "task-3" / "data" / "superstore_bi_ready.csv"
KPI_JSON = TASK5_DIR / "output" / "kpi_summary.json"
TASK4_JSON = REPO_ROOT / "task-4" / "reports" / "task4_metrics.json"
REPORTS_DIR = TASK5_DIR / "reports"
SNAPSHOT_PNG = REPORTS_DIR / "dashboard_snapshot.png"
PDF_PATH = REPORTS_DIR / "ApexPlanet_Final_Executive_Report.pdf"


def build_dashboard_snapshot() -> Path:
    """Create a crisp 4-panel dashboard visual snapshot to embed in the PDF."""
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    df = pd.read_csv(DATA_CSV)

    plt.rcParams["text.parse_math"] = False
    fig = plt.figure(figsize=(12, 5.4), facecolor="#f8fafc")
    gs = fig.add_gridspec(2, 2, hspace=0.42, wspace=0.25)

    # Panel 1: Monthly Sales & Profit Trend
    ax1 = fig.add_subplot(gs[0, 0])
    monthly = df.groupby("order_year_month", as_index=False)[["sales", "profit"]].sum().sort_values("order_year_month")
    ax1.plot(monthly["order_year_month"], monthly["sales"] / 1000, color="#1d4ed8", linewidth=2, label="Sales ($K)")
    ax1.plot(monthly["order_year_month"], monthly["profit"] / 1000, color="#10b981", linewidth=2, label="Profit ($K)")
    ax1.set_title("Monthly Sales & Profit Trend ($K)", fontsize=10, fontweight="bold", color="#0f172a")
    ax1.set_xticks(monthly["order_year_month"][::4])
    ax1.tick_params(axis="x", labelsize=7.5, rotation=20)
    ax1.legend(fontsize=7.5, loc="upper right")

    # Panel 2: Category Share Donut
    ax2 = fig.add_subplot(gs[0, 1])
    cat = df.groupby("category")["sales"].sum()
    ax2.pie(
        cat.values,
        labels=[f"{k}\n(${v/1e6:.2f}M)" for k, v in cat.items()],
        autopct="%1.1f%%",
        startangle=140,
        colors=["#2563eb", "#10b981", "#f59e0b"],
        wedgeprops=dict(width=0.52, edgecolor="white"),
        textprops=dict(fontsize=8),
    )
    ax2.set_title("Revenue Mix by Category", fontsize=10, fontweight="bold", color="#0f172a")

    # Panel 3: Regional Profit vs Sales
    ax3 = fig.add_subplot(gs[1, 0])
    reg = df.groupby("region", as_index=False)[["sales", "profit"]].sum().sort_values("profit", ascending=True)
    ax3.barh(reg["region"], reg["profit"] / 1000, color="#0d9488")
    ax3.set_title("Regional Operating Profit ($K)", fontsize=10, fontweight="bold", color="#0f172a")
    ax3.tick_params(axis="both", labelsize=8)

    # Panel 4: Discount Band Margin %
    ax4 = fig.add_subplot(gs[1, 1])
    band_order = ["0% (None)", "1%-10%", "11%-20%", "21%-30%", ">30% (Heavy)"]
    disc = df.groupby("discount_band")["profit_margin_pct"].mean().reindex(band_order)
    bar_cols = ["#10b981" if v >= 0 else "#ef4444" for v in disc.values]
    ax4.bar(disc.index, disc.values, color=bar_cols)
    ax4.axhline(0, color="#0f172a", linewidth=0.8)
    ax4.set_title("Avg Margin (%) by Discount Band", fontsize=10, fontweight="bold", color="#0f172a")
    ax4.tick_params(axis="x", labelsize=7, rotation=15)
    ax4.tick_params(axis="y", labelsize=8)

    fig.suptitle(
        "APEXPLANET EXECUTIVE DASHBOARD SNAPSHOT  |  Sales: $6.26M  •  Profit: $532.6K (8.51%)  •  Orders: 5,000  •  Customers: 700",
        fontsize=10.5,
        fontweight="bold",
        color="#1e3a8a",
        y=0.98,
    )
    plt.savefig(SNAPSHOT_PNG, dpi=250, bbox_inches="tight", facecolor="#f8fafc")
    plt.close()
    return SNAPSHOT_PNG


def draw_header_footer(canvas, doc):
    """Draw ApexPlanet branded header bar and page footer on each page."""
    canvas.saveState()
    page_w, page_h = A4

    # Top brand stripe
    canvas.setFillColor(colors.HexColor("#0f172a"))
    canvas.rect(0, page_h - 18 * mm, page_w, 18 * mm, fill=1, stroke=0)
    canvas.setFillColor(colors.HexColor("#3b82f6"))
    canvas.rect(0, page_h - 19.2 * mm, page_w, 1.2 * mm, fill=1, stroke=0)

    canvas.setFillColor(colors.white)
    canvas.setFont("Helvetica-Bold", 12)
    canvas.drawString(15 * mm, page_h - 10 * mm, "APEXPLANET DATA ANALYTICS")
    canvas.setFont("Helvetica", 8.5)
    canvas.setFillColor(colors.HexColor("#cbd5e1"))
    canvas.drawString(15 * mm, page_h - 14.5 * mm, "Executive Summary Report  |  Superstore Sales Performance, Advanced Analytics & Automation")
    canvas.drawRightString(page_w - 15 * mm, page_h - 11.5 * mm, f"Page {doc.page} of 2")

    # Bottom footer
    canvas.setStrokeColor(colors.HexColor("#cbd5e1"))
    canvas.line(15 * mm, 12 * mm, page_w - 15 * mm, 12 * mm)
    canvas.setFillColor(colors.HexColor("#64748b"))
    canvas.setFont("Helvetica", 7.5)
    canvas.drawString(15 * mm, 7.5 * mm, "Prepared by Rohit Kumar Verma (@rkv22)  |  Repository: github.com/rkv22/APEXPLANET-DATA-ANALYTICS-")
    canvas.drawRightString(page_w - 15 * mm, 7.5 * mm, "Release v1.0.0  •  Confidential")
    canvas.restoreState()


def generate_pdf() -> None:
    snapshot_path = build_dashboard_snapshot()
    kpi = json.loads(KPI_JSON.read_text(encoding="utf-8"))
    t4 = json.loads(TASK4_JSON.read_text(encoding="utf-8"))

    styles = getSampleStyleSheet()
    h2_style = ParagraphStyle(
        "H2Brand",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=11.5,
        textColor=colors.HexColor("#1e3a8a"),
        spaceBefore=6,
        spaceAfter=4,
    )
    body_style = ParagraphStyle(
        "BodyBrand",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=8.7,
        leading=12.2,
        textColor=colors.HexColor("#1e293b"),
        spaceAfter=4,
    )
    bullet_style = ParagraphStyle(
        "BulletBrand",
        parent=body_style,
        leftIndent=8,
        spaceAfter=3.5,
    )

    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        leftMargin=15 * mm,
        rightMargin=15 * mm,
        topMargin=23 * mm,
        bottomMargin=16 * mm,
    )

    story = []

    # ---------------- PAGE 1 ----------------
    story.append(Paragraph("1. Executive Summary & Core KPIs", h2_style))
    story.append(
        Paragraph(
            "Over a 30-day end-to-end analytics engagement for <b>ApexPlanet</b>, we engineered an automated data pipeline, "
            "SQL star-schema warehouse, executive BI dashboards, statistical hypothesis tests, customer clustering, and predictive models "
            "on <b>5,000</b> retail transactions (Jan 2023 – Nov 2024) spanning <b>700 customers</b> and <b>4 US regions</b>.",
            body_style,
        )
    )

    kpi_table = Table(
        [
            ["Total Sales", "Operating Profit", "Profit Margin", "Active Customers", "Total Orders", "Loss Order Rate"],
            [
                f"${kpi['total_sales']:,.0f}",
                f"${kpi['total_profit']:,.0f}",
                f"{kpi['profit_margin_pct']:.2f}%",
                f"{kpi['unique_customers']:,}",
                f"{kpi['total_orders']:,}",
                f"{kpi['loss_order_rate_pct']:.2f}%",
            ],
        ],
        colWidths=[30 * mm] * 6,
    )
    kpi_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e3a8a")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 8),
            ("BACKGROUND", (0, 1), (-1, 1), colors.HexColor("#eff6ff")),
            ("TEXTCOLOR", (0, 1), (-1, 1), colors.HexColor("#0f172a")),
            ("FONTNAME", (0, 1), (-1, 1), "Helvetica-Bold"),
            ("FONTSIZE", (0, 1), (-1, 1), 10.5),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("BOX", (0, 0), (-1, -1), 0.75, colors.HexColor("#bfdbfe")),
            ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ])
    )
    story.append(kpi_table)
    story.append(Spacer(1, 5))

    story.append(Paragraph("2. Executive BI Dashboard Snapshot", h2_style))
    story.append(Image(str(snapshot_path), width=178 * mm, height=80 * mm))
    story.append(Spacer(1, 4))

    story.append(Paragraph("3. Top 5 Analytical Insights (Insights 1–3)", h2_style))
    tt_disc = t4["statistics"]["ttest_discount_profit"]
    tt_cat = t4["statistics"]["ttest_tech_vs_furn_profit"]
    story.append(
        Paragraph(
            f"<b>Insight 1 — Discounting Beyond 10% Destroys Operating Margins:</b> Zero-discount orders generate a <b>+24.92%</b> margin "
            f"with 0% losses, whereas discounts &gt;10% flip average order profit from <b>${tt_disc['low_disc_mean']:,.2f}</b> to "
            f"<b>${tt_disc['high_disc_mean']:,.2f}</b> (Welch's t = {tt_disc['t_statistic']:.2f}, p &lt; 0.001). All 728 orders discounted above 20% lost money.",
            bullet_style,
        )
    )
    story.append(
        Paragraph(
            f"<b>Insight 2 — Technology Drives 70%+ of Net Profit While Furniture Bleeds:</b> Technology averages <b>${tt_cat['tech_mean']:,.2f}</b> "
            f"profit/order vs. Furniture at <b>${tt_cat['furn_mean']:,.2f}</b> (t = {tt_cat['t_statistic']:.2f}, p &lt; 0.001). Furnishings, Tables, and Bookcases are net negative.",
            bullet_style,
        )
    )
    story.append(
        Paragraph(
            "<b>Insight 3 — East &amp; South Lead Profit; Central Lags on Margin:</b> East generates <b>$1.66M</b> sales (<b>$146.1K</b> profit) and "
            "North Carolina ranks #1 in state profit (<b>$68.2K</b>, 12.54% margin), while Central trails at 6.57% margin due to Texas/Michigan discounting.",
            bullet_style,
        )
    )

    # ---------------- PAGE 2 ----------------
    story.append(PageBreak())

    story.append(Paragraph("4. Advanced Analytics Insights & Predictive Visuals (Insights 4–5)", h2_style))
    story.append(
        Paragraph(
            "<b>Insight 4 — Four Distinct Customer Segments Identified via K-Means &amp; PCA:</b> "
            "181 <b>Champions</b> average $11,074 spend and $1,718 profit (7% avg discount), while 182 <b>Discount-Eroded</b> buyers average $9,031 spend "
            "but <b>-$374 net loss</b> due to 18% average discounting.",
            bullet_style,
        )
    )
    story.append(
        Paragraph(
            f"<b>Insight 5 — Predictive Modeling &amp; Time Series Forecasting:</b> Linear Regression explains <b>{t4['predictive_models']['linear_regression']['r2_score']*100:.1f}%</b> "
            f"of profit variance (RMSE ${t4['predictive_models']['linear_regression']['rmse']:,.2f}), and Logistic Regression classifies order profitability with "
            f"<b>100%</b> test accuracy—identifying <b>Discount</b>, <b>Technology Category</b>, and <b>Sales</b> as the top 3 drivers. "
            f"3-Month SMA forecasts next month at <b>${t4['time_series']['next_month_sma3_forecast']:,.0f}</b>.",
            bullet_style,
        )
    )

    pca_img = REPO_ROOT / "task-4" / "reports" / "clustering_pca_2d.png"
    reg_img = REPO_ROOT / "task-4" / "reports" / "model_regression_eval.png"
    img_row = Table(
        [[Image(str(pca_img), width=86 * mm, height=52 * mm), Image(str(reg_img), width=88 * mm, height=52 * mm)]],
        colWidths=[89 * mm, 89 * mm],
    )
    img_row.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER"), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    story.append(img_row)
    story.append(Spacer(1, 5))

    story.append(Paragraph("5. Top 3 Strategic Business Recommendations", h2_style))
    cell_style = ParagraphStyle(
        "CellBrand",
        parent=body_style,
        fontSize=8,
        leading=10.5,
        spaceAfter=0,
    )
    recs = Table(
        [
            ["#", "Strategic Recommendation", "Target Segment / Area", "Expected Business Impact"],
            [
                Paragraph("<b>1</b>", cell_style),
                Paragraph("Enforce a 10% automated discount cap on Furniture and require manager approval above 15%.", cell_style),
                Paragraph("Furniture (Tables, Bookcases, Furnishings)", cell_style),
                Paragraph("Eliminates majority of the $387K losses from >10% discounts; lifts margin from 8.5% toward 14%+.", cell_style),
            ],
            [
                Paragraph("<b>2</b>", cell_style),
                Paragraph("Retarget the 182 Discount-Eroded buyers with Technology &amp; Office Supplies value bundles instead of price cuts.", cell_style),
                Paragraph("Cluster 2 (182 customers, -4.27% margin)", cell_style),
                Paragraph("Converts -$68K cumulative segment loss into positive contribution while preserving $1.64M revenue.", cell_style),
            ],
            [
                Paragraph("<b>3</b>", cell_style),
                Paragraph("Replicate North Carolina/West pricing discipline in Central states (TX, MI, IL) and prioritize Tech cross-sell.", cell_style),
                Paragraph("Central Region &amp; Tech Accessories", cell_style),
                Paragraph("Closes the 305 bps margin gap between Central (6.57%) and West (9.62%), adding ~$50K+ annual profit.", cell_style),
            ],
        ],
        colWidths=[10 * mm, 62 * mm, 42 * mm, 64 * mm],
    )
    recs.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1e3a8a")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("LEADING", (0, 0), (-1, -1), 10.5),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f8fafc")]),
            ("BOX", (0, 0), (-1, -1), 0.75, colors.HexColor("#cbd5e1")),
            ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#e2e8f0")),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ])
    )
    story.append(recs)
    story.append(Spacer(1, 6))

    story.append(Paragraph("6. Automated Analytics Pipeline & Reproducibility Architecture", h2_style))
    story.append(
        Paragraph(
            "<b>Daily Automation:</b> <code>task-5/scripts/automated_pipeline.py</code> runs automatically every day at 06:00 UTC via "
            "<b>GitHub Actions</b> (<code>.github/workflows/daily_analytics_pipeline.yml</code>), ingesting raw data, cleaning and validating records, "
            "recomputing executive/regional/discount KPIs, and publishing styled Excel workbooks (<code>ApexPlanet_Automated_KPI_Report.xlsx</code>) "
            "and JSON telemetry. Full codebase, SQL warehouse, interactive BI dashboards, and ML notebooks are tagged at <b>v1.0.0</b>.",
            body_style,
        )
    )

    doc.build(story, onFirstPage=draw_header_footer, onLaterPages=draw_header_footer)
    print(f"[+] Branded 2-page Executive PDF Report created: {PDF_PATH}")


if __name__ == "__main__":
    generate_pdf()
