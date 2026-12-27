# 🪐 APEXPLANET DATA ANALYTICS

Welcome to the **ApexPlanet Data Analytics** repository. This repository organizes all tasks, datasets, exploratory analyses, SQL pipelines, visualization exports, scripts, reports, and interactive dashboards.

---

## 📁 Repository Structure

```text
APEXPLANET-DATA-ANALYTICS-/
├── .gitignore
├── requirements.txt
├── README.md                                  # Main project index
├── task-1/                                    # TASK 1: Foundational Setup & EDA
│   ├── data/
│   ├── notebooks/
│   │   └── 01_exploratory_data_analysis.ipynb
│   ├── scripts/
│   ├── reports/
│   ├── dashboards/
│   │   └── index.html
│   └── README.md
├── task-2/                                    # TASK 2: SQL for Data Extraction
│   ├── data/
│   │   └── superstore_analytics.db            # SQLite DB (flat + star schema + views)
│   ├── sql/
│   │   ├── 01_sql_fundamentals.sql
│   │   ├── 02_advanced_sql.sql
│   │   └── 03_business_questions.sql
│   ├── scripts/
│   ├── notebooks/
│   │   └── 02_python_sql_integration.ipynb
│   ├── reports/
│   └── README.md
└── task-3/                                    # TASK 3: Data Visualization & Dashboarding
    ├── data/
    │   ├── superstore_bi_ready.csv
    │   └── superstore_bi_ready.xlsx           # Power BI / Tableau ready workbook
    ├── scripts/
    ├── notebooks/
    │   └── 03_data_visualization_dashboarding.ipynb
    ├── exports/
    │   ├── png/                               # Matplotlib, Seaborn & Plotly PNGs
    │   └── html/                              # Interactive Plotly HTML charts
    ├── dashboards/
    │   └── executive_bi_dashboard.html        # Interactive Bar, Line, Pie, Map & Matrix + Slicers
    ├── powerbi/
    │   ├── DAX_Measures_and_Columns.dax
    │   └── PowerBI_Tableau_Setup_Guide.md
    └── README.md
```

---

## 📌 Tasks Overview

| Task | Title | Timeline | Status | Link |
| :---: | :--- | :---: | :---: | :--- |
| **01** | **Foundational Setup & Exploratory Data Analysis (EDA)** | 6 Days | ✅ Completed | [Explore Task 1](./task-1/README.md) |
| **02** | **SQL for Data Extraction** | 7 Days | ✅ Completed | [Explore Task 2](./task-2/README.md) |
| **03** | **Data Visualization & Dashboarding** | 7 Days | ✅ Completed | [Explore Task 3](./task-3/README.md) |

---

## 🚀 Quickstart

```bash
# Clone the repository
git clone https://github.com/rkv22/APEXPLANET-DATA-ANALYTICS-.git
cd APEXPLANET-DATA-ANALYTICS-

# Set up virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Run Task 1 (Foundational Setup & EDA)
```bash
cd task-1
python scripts/download_data.py
python scripts/data_cleaning.py
python scripts/generate_eda_visualizations.py
jupyter notebook notebooks/01_exploratory_data_analysis.ipynb
```

### Run Task 2 (SQL for Data Extraction)
```bash
cd task-2
python scripts/setup_database.py
python scripts/run_sql_queries.py
jupyter notebook notebooks/02_python_sql_integration.ipynb
```

### Run Task 3 (Data Visualization & Dashboarding)
```bash
cd task-3
python scripts/prepare_bi_dataset.py
python scripts/generate_matplotlib_plots.py
python scripts/generate_seaborn_plots.py
python scripts/generate_plotly_charts.py
python scripts/build_executive_dashboard.py
jupyter notebook notebooks/03_data_visualization_dashboarding.ipynb
open dashboards/executive_bi_dashboard.html
```

---

## 👤 Author
**Rohit Kumar Verma**  
GitHub: [@rkv22](https://github.com/rkv22)
