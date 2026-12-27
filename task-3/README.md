# 📊 TASK - 3: Data Visualization & Dashboarding

**Timeline:** 7 Days  
**Organization:** ApexPlanet  
**Domain:** Retail & E-Commerce Sales Analytics  
**Tools Stack:** Python (`Matplotlib`, `Seaborn`, `Plotly`, `Kaleido`), Jupyter Notebook, Power BI Desktop / Tableau Public (DAX + Interactive Web BI Dashboard)

---

## 🎯 Objective
Create professional static, statistical, and interactive data visualizations in Python, export them as high-resolution **PNG** and **HTML** files, and build an executive **Power BI / Tableau** dashboard featuring **Bar, Line, Pie, Map, and Matrix** visuals with **slicers, filters, calculated columns, and DAX measures**.

---

## 📂 Task 3 Directory Structure

```text
task-3/
├── data/
│   ├── superstore_bi_ready.csv                    # Enriched BI dataset (5,000 rows x 32 cols)
│   └── superstore_bi_ready.xlsx                   # Multi-sheet Excel (Orders, Monthly_Summary, State_Summary)
├── scripts/
│   ├── prepare_bi_dataset.py                      # Enriches Task 1 cleaned CSV with state codes & BI tiers
│   ├── generate_matplotlib_plots.py               # Day 14: Line, Bar, Scatter & Histogram plots (PNG)
│   ├── generate_seaborn_plots.py                  # Day 14-15: Heatmap, Pairplot & Boxen plots (PNG)
│   ├── generate_plotly_charts.py                  # Day 15: Interactive Plotly charts (HTML + PNG)
│   ├── build_executive_dashboard.py               # Generates interactive Power BI-style web dashboard
│   └── create_task3_notebook.py                   # Generates the Task 3 Jupyter Notebook
├── notebooks/
│   └── 03_data_visualization_dashboarding.ipynb   # Executed notebook with all plots & outputs
├── exports/
│   ├── png/                                       # 11 high-resolution PNG chart exports
│   │   ├── mpl_01_line_monthly_trend.png
│   │   ├── mpl_02_bar_category_performance.png
│   │   ├── mpl_03_scatter_sales_vs_profit.png
│   │   ├── mpl_04_histogram_distributions.png
│   │   ├── sns_01_heatmap_correlation_and_region_cat.png
│   │   ├── sns_02_pairplot_metrics.png
│   │   ├── sns_03_boxen_profit_by_subcategory.png
│   │   ├── plotly_01_monthly_trend.png
│   │   ├── plotly_02_sales_profit_bubble.png
│   │   ├── plotly_03_category_sunburst.png
│   │   └── plotly_04_us_state_map.png
│   └── html/                                      # 4 standalone interactive Plotly HTML charts
│       ├── plotly_01_monthly_trend.html
│       ├── plotly_02_sales_profit_bubble.html
│       ├── plotly_03_category_sunburst.html
│       └── plotly_04_us_state_map.html
├── dashboards/
│   └── executive_bi_dashboard.html                # Interactive BI Dashboard (Bar, Line, Pie, Map, Matrix + Slicers)
├── powerbi/
│   ├── DAX_Measures_and_Columns.dax               # Complete Power BI DAX formulas
│   └── PowerBI_Tableau_Setup_Guide.md             # Step-by-step Power BI & Tableau setup guide
├── requirements.txt
└── README.md                                      # Complete Task 3 documentation
```

---

## 🗓️ Activity Breakdown

### 1. Day 14–15: Python Visualization & Exports
- **Matplotlib (`scripts/generate_matplotlib_plots.py`):**
  - **Line Plot:** Monthly Sales & Profit trajectory with shaded spread and peak-month annotation (`mpl_01_line_monthly_trend.png`).
  - **Bar Plot:** Grouped Category Sales vs. Profit & horizontal Sub-Category Net Profit with loss highlighting (`mpl_02_bar_category_performance.png`).
  - **Scatter Plot:** Order Sales vs. Profit colored by Category, bubble-sized by Quantity, with break-even threshold (`mpl_03_scatter_sales_vs_profit.png`).
  - **Histogram:** 4-panel distribution grid (Sales, Profit, Profit Margin %, Shipping Days) with Mean & Median markers (`mpl_04_histogram_distributions.png`).
- **Seaborn (`scripts/generate_seaborn_plots.py`):**
  - **Heatmaps:** Dual-panel Correlation Matrix + Region × Category Profit Margin % pivot heatmap (`sns_01_heatmap_correlation_and_region_cat.png`).
  - **Pairplot:** Multivariate KDE + scatter matrix across Categories (`sns_02_pairplot_metrics.png`).
  - **Boxen Plot:** Tail-aware distribution of Profit across Sub-Categories & Margin % across Discount Bands (`sns_03_boxen_profit_by_subcategory.png`).
- **Plotly Interactive Charts (`scripts/generate_plotly_charts.py`):**
  - Dual-axis Monthly Sales, Profit & Margin Trend (`plotly_01_monthly_trend.html` / `.png`)
  - Sub-Category Profitability Bubble Matrix (`plotly_02_sales_profit_bubble.html` / `.png`)
  - Region → Category → Sub-Category Sunburst Hierarchy (`plotly_03_category_sunburst.html` / `.png`)
  - US State Profitability Choropleth Map (`plotly_04_us_state_map.html` / `.png`)

### 2. Day 16–18: Power BI / Tableau Basics & Executive Dashboard
- **BI-Ready Data Pipeline (`scripts/prepare_bi_dataset.py`):**
  - Exports `data/superstore_bi_ready.csv` and `data/superstore_bi_ready.xlsx` (containing `Orders`, `Monthly_Summary`, and `State_Summary` sheets) enriched with `state_code`, `discount_band`, and `profit_status`.
- **DAX Calculated Columns & Measures (`powerbi/DAX_Measures_and_Columns.dax`):**
  - Calculated Columns: `Discount Tier`, `Profit Status`, `Shipping Speed Tier`, `Year Quarter Label`.
  - Measures: `Total Sales`, `Total Profit`, `Total Orders`, `Profit Margin %`, `Avg Order Value`, `Loss Making Orders`, `Loss Order Rate %`, `Revenue Share %`, `YTD Sales`, `MoM Sales Growth %`, `YoY Sales Growth %`.
- **Interactive BI Dashboard (`dashboards/executive_bi_dashboard.html`):**
  - Built a standalone interactive Power BI / Tableau–style dashboard powered by all 5,000 order records, featuring:
    - **Slicers & Filters:** Order Year, Region, Category, Customer Segment, Ship Mode + Reset button.
    - **5 Dynamic KPI Cards:** Total Sales, Total Profit, Profit Margin %, Total Orders, Loss Order Rate %.
    - **All 5 Required Chart Types:** Line Chart (Monthly Trend), Pie/Donut Chart (Segment Share), Bar Chart (Sub-Category Sales vs. Profit), US Choropleth Map (State Profitability), and Interactive Matrix Table (Category → Sub-Category × Year).
- **Power BI & Tableau Walkthrough:** Full step-by-step setup guide in [`powerbi/PowerBI_Tableau_Setup_Guide.md`](./powerbi/PowerBI_Tableau_Setup_Guide.md).

---

## 🚀 Quickstart & Reproduction

From the repository root (with `.venv` activated):

```bash
# 1. Prepare BI-ready CSV and Excel workbook
python task-3/scripts/prepare_bi_dataset.py

# 2. Generate all Matplotlib, Seaborn & Plotly exports (PNG + HTML)
python task-3/scripts/generate_matplotlib_plots.py
python task-3/scripts/generate_seaborn_plots.py
python task-3/scripts/generate_plotly_charts.py

# 3. Build interactive Executive BI Dashboard
python task-3/scripts/build_executive_dashboard.py

# 4. Launch Jupyter Notebook or open the BI Dashboard in browser
jupyter notebook task-3/notebooks/03_data_visualization_dashboarding.ipynb
open task-3/dashboards/executive_bi_dashboard.html
```

---

## 📦 Deliverables Checklist
- [x] Matplotlib plots (Line, Bar, Scatter, Histogram) exported as PNG (`task-3/exports/png/`)
- [x] Seaborn advanced plots (Heatmap, Pairplot, Boxen) exported as PNG (`task-3/exports/png/`)
- [x] Interactive Plotly plots exported as both HTML (`task-3/exports/html/`) and PNG (`task-3/exports/png/`)
- [x] Executed Jupyter Notebook with embedded charts & outputs (`task-3/notebooks/03_data_visualization_dashboarding.ipynb`)
- [x] BI-ready dataset & Excel workbook (`task-3/data/superstore_bi_ready.xlsx`)
- [x] Power BI DAX Calculated Columns & Measures (`task-3/powerbi/DAX_Measures_and_Columns.dax`)
- [x] Power BI / Tableau Setup Guide (`task-3/powerbi/PowerBI_Tableau_Setup_Guide.md`)
- [x] Interactive Executive BI Dashboard with Bar, Line, Pie, Map, Matrix & Slicers (`task-3/dashboards/executive_bi_dashboard.html`)

---

## 👤 Author
**Rohit Kumar Verma**  
GitHub: [@rkv22](https://github.com/rkv22)
