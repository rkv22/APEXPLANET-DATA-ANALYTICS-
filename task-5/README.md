# 🚀 TASK - 5: Final Report, Automation & Presentation

**Timeline:** 4 Days  
**Organization:** ApexPlanet  
**Release Tag:** `v1.0.0`

---

## 🎯 Objective
Deliver an executive-ready **2-page branded PDF summary report**, build an **automated end-to-end Python ETL & Excel KPI pipeline** scheduled via **GitHub Actions** (plus Windows Task Scheduler script), and finalize the repository release (`v1.0.0`).

---

## 📂 Task 5 Directory Structure

```text
task-5/
├── scripts/
│   ├── automated_pipeline.py                    # End-to-end ETL: load -> clean -> KPIs -> Excel/JSON
│   ├── generate_executive_pdf.py                # Generates branded 2-page Executive Summary PDF
│   └── schedule_windows_task.bat                # Windows Task Scheduler automation script
├── reports/
│   ├── dashboard_snapshot.png                   # 4-panel Executive Dashboard visual snapshot
│   └── ApexPlanet_Final_Executive_Report.pdf    # Final 2-page branded Executive Summary PDF
├── output/
│   ├── processed_superstore.csv                 # Automated pipeline processed output (5,000 rows)
│   ├── ApexPlanet_Automated_KPI_Report.xlsx     # Styled 5-sheet Excel KPI workbook
│   └── kpi_summary.json                         # Machine-readable KPI summary JSON
├── requirements.txt
└── README.md                                    # Task 5 documentation
```

*(Plus GitHub Actions workflow at [`.github/workflows/daily_analytics_pipeline.yml`](../.github/workflows/daily_analytics_pipeline.yml))*

---

## 🗓️ Activity Breakdown

### 1. Day 27: Branded 2-Page Executive Summary PDF (`reports/ApexPlanet_Final_Executive_Report.pdf`)
- **Page 1:**
  - ApexPlanet dark-navy branded header & footer
  - Executive Summary & KPI Summary Table (`\$6,258,802` Sales, `\$532,605` Profit, `8.51%` Margin, `700` Customers, `5,000` Orders, `24.22%` Loss Rate)
  - Embedded **Dashboard Snapshot** (`reports/dashboard_snapshot.png`)
  - Top Analytical Insights 1–3 (Discount cliff, Category profitability gap, Regional performance)
- **Page 2:**
  - Insights 4–5 with embedded **Customer Segmentation PCA** & **Linear Regression** charts
  - **Top 3 Strategic Business Recommendations** with target segments & expected financial impact
  - Automated Pipeline & Reproducibility Architecture overview

### 2. Day 28–29: Automated Pipeline (`scripts/automated_pipeline.py`) & Scheduling
- **Pipeline Workflow:**
  1. Loads raw data (`task-1/data/raw/superstore_sales.csv`)
  2. Cleans missing values/duplicates, parses dates, engineers shipping, margin & discount-band features
  3. Saves cleaned CSV to `task-5/output/processed_superstore.csv`
  4. Computes Executive, Category, Regional, Monthly, and Discount-Band KPIs
  5. Exports styled multi-sheet Excel report (`task-5/output/ApexPlanet_Automated_KPI_Report.xlsx`) + `task-5/output/kpi_summary.json`
- **Automated Scheduling:**
  - **GitHub Actions (`.github/workflows/daily_analytics_pipeline.yml`):** Scheduled daily at `06:00 UTC` via `cron: '0 6 * * *'` (plus manual `workflow_dispatch`), uploading Excel/CSV/JSON artifacts automatically.
  - **Windows Task Scheduler (`scripts/schedule_windows_task.bat`):** One-click `.bat` script using `schtasks` for local daily execution at `08:00 AM`.

### 3. Day 30: Final Submission (`v1.0.0`)
- Clean root `requirements.txt` & modular folder structure across `task-1/` through `task-5/`
- Tagged release **`v1.0.0`** on GitHub

---

## 🚀 Quickstart

```bash
# Run automated KPI pipeline & generate Excel/JSON outputs
python task-5/scripts/automated_pipeline.py

# Regenerate the 2-page branded Executive PDF report
python task-5/scripts/generate_executive_pdf.py
```

---

## 📦 Deliverables & Final Submission LinkedIn Post
- [x] Branded 2-Page Executive PDF Report (`task-5/reports/ApexPlanet_Final_Executive_Report.pdf`)
- [x] Automated ETL & Excel KPI Script (`task-5/scripts/automated_pipeline.py`)
- [x] GitHub Actions Daily Schedule (`.github/workflows/daily_analytics_pipeline.yml`)
- [x] Styled Automated Excel Report (`task-5/output/ApexPlanet_Automated_KPI_Report.xlsx`)
- [x] GitHub Release Tag `v1.0.0`

### 📣 Final Submission LinkedIn Post
> Excited to share my final submission for the ApexPlanet Data Analytics internship! Completed all 5 tasks—from EDA & SQL star-schema extraction to interactive BI dashboards, K-Means clustering, predictive modeling, and an automated GitHub Actions KPI pipeline—summarized in a 2-page executive report. Check out the full repository (v1.0.0) in the comments! #DataAnalytics #Python #SQL #PowerBI #MachineLearning #ApexPlanet

---

## 👤 Author
**Rohit Kumar Verma**  
GitHub: [@rkv22](https://github.com/rkv22)
