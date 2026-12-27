# 🪐 APEXPLANET DATA ANALYTICS

Welcome to the **ApexPlanet Data Analytics** end-to-end portfolio repository (**Release `v1.0.0`**). Across **30 days and 5 structured tasks**, this project transforms raw retail transaction data (`5,000` orders, `700` customers, `4` US regions) into cleaned datasets, a SQLite star-schema warehouse, interactive BI dashboards, statistical & ML insights, and a daily automated reporting pipeline.

---

## 📁 Repository Structure

```text
APEXPLANET-DATA-ANALYTICS-/
├── .github/
│   └── workflows/
│       └── daily_analytics_pipeline.yml          # Daily scheduled GitHub Actions KPI pipeline
├── .gitignore
├── requirements.txt                              # Unified pinned Python dependencies
├── README.md                                     # Main portfolio index (Tasks 1–5)
├── task-1/                                       # TASK 1: Foundational Setup & EDA (6 Days)
│   ├── data/                                     # Raw & cleaned Superstore datasets + SQLite DB
│   ├── notebooks/01_exploratory_data_analysis.ipynb
│   ├── scripts/                                  # Download, cleaning, visualization scripts
│   ├── reports/                                  # 7 EDA PNGs + Executive Summary
│   ├── dashboards/index.html                     # Initial Plotly dashboard
│   └── README.md
├── task-2/                                       # TASK 2: SQL for Data Extraction (7 Days)
│   ├── data/superstore_analytics.db              # Flat table + Star Schema + 3 SQL Views
│   ├── sql/                                      # Fundamentals, Advanced SQL & 10 Business Questions
│   ├── scripts/                                  # Reusable DatabaseManager + runner scripts
│   ├── notebooks/02_python_sql_integration.ipynb
│   ├── reports/                                  # SQL Insights Report + 3 charts
│   └── README.md
├── task-3/                                       # TASK 3: Data Visualization & Dashboarding (7 Days)
│   ├── data/                                     # BI-ready CSV & multi-sheet Excel workbook
│   ├── exports/png/ & exports/html/              # 11 PNGs + 4 interactive Plotly HTML charts
│   ├── dashboards/
│   │   ├── executive_bi_dashboard.html           # 6 KPIs, 7 visuals + Date/Region/Category filters
│   │   ├── ApexPlanet_Superstore_Executive_Dashboard.twbx
│   │   └── Publishing_Guide.md
│   ├── powerbi/                                  # DAX measures & Power BI / Tableau setup guide
│   ├── notebooks/03_data_visualization_dashboarding.ipynb
│   └── README.md
├── task-4/                                       # TASK 4: Advanced Analytics (6 Days)
│   ├── scripts/                                  # Stats, Time Series, K-Means Clustering & ML models
│   ├── notebooks/04_advanced_analytics_modeling.ipynb
│   ├── models/                                   # Saved joblib Logistic & Linear Regression models
│   ├── reports/                                  # Metrics JSON, cluster profiles & 7 analytical PNGs
│   └── README.md
└── task-5/                                       # TASK 5: Final Report, Automation & Presentation (4 Days)
    ├── scripts/                                  # Automated KPI pipeline + 2-page PDF generator
    ├── reports/ApexPlanet_Final_Executive_Report.pdf
    ├── output/                                   # Processed CSV, styled Excel KPI report & JSON
    └── README.md
```

---

## 📌 Complete Program Roadmap (Tasks 1–5)

| Task | Title | Timeline | Key Highlights | Status | Link |
| :---: | :--- | :---: | :--- | :---: | :--- |
| **01** | **Foundational Setup & EDA** | 6 Days | Python setup, data cleaning, feature engineering, 7 EDA charts | ✅ Completed | [Explore Task 1](./task-1/README.md) |
| **02** | **SQL for Data Extraction** | 7 Days | Star schema, CTEs, Window functions, Views, 10 SQL business Qs | ✅ Completed | [Explore Task 2](./task-2/README.md) |
| **03** | **Data Visualization & Dashboarding** | 7 Days | Matplotlib, Seaborn, Plotly HTML/PNG, DAX, `.twbx` & 7-visual BI Dashboard | ✅ Completed | [Explore Task 3](./task-3/README.md) |
| **04** | **Advanced Analytics (Basic)** | 6 Days | t-test, chi-square, 95% CIs, Time Series SMA, 4-cluster K-Means + PCA, ML models | ✅ Completed | [Explore Task 4](./task-4/README.md) |
| **05** | **Final Report, Automation & Presentation** | 4 Days | Branded 2-page PDF, automated Excel/JSON pipeline, GitHub Actions, `v1.0.0` | ✅ Completed | [Explore Task 5](./task-5/README.md) |

---

## 🚀 Quickstart

```bash
# 1. Clone repository
git clone https://github.com/rkv22/APEXPLANET-DATA-ANALYTICS-.git
cd APEXPLANET-DATA-ANALYTICS-

# 2. Create virtual environment and install dependencies
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Reproduce Any Stage
```bash
# Task 1: Ingest, Clean & EDA
python task-1/scripts/download_data.py && python task-1/scripts/data_cleaning.py

# Task 2: SQL Star Schema & 10 Business Queries
python task-2/scripts/setup_database.py && python task-2/scripts/run_sql_queries.py

# Task 3: BI Dataset, Exports & Interactive Dashboard
python task-3/scripts/prepare_bi_dataset.py && python task-3/scripts/build_executive_dashboard.py

# Task 4: Statistical Tests, Clustering & Predictive Models
python task-4/scripts/run_advanced_analytics.py

# Task 5: Automated Excel KPI Pipeline & 2-Page Branded PDF Report
python task-5/scripts/automated_pipeline.py && python task-5/scripts/generate_executive_pdf.py
```

---

## 👤 Author
**Rohit Kumar Verma**  
GitHub: [@rkv22](https://github.com/rkv22)
