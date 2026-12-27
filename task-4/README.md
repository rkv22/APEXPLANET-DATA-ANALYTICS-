# 🧪 TASK - 4: Advanced Analytics (Basic)

**Timeline:** 6 Days  
**Organization:** ApexPlanet  
**Domain:** Retail & E-Commerce Sales Analytics  
**Libraries:** `scipy.stats`, `statsmodels`, `scikit-learn`, `pandas`, `numpy`, `matplotlib`, `seaborn`

---

## 🎯 Objective
Apply statistical hypothesis testing, time-series decomposition and forecasting, K-Means customer segmentation with PCA, and supervised predictive modeling (Classification & Regression) to turn raw transaction history into forward-looking decisions.

---

## 📂 Task 4 Directory Structure

```text
task-4/
├── scripts/
│   ├── run_advanced_analytics.py             # End-to-end stats, time-series, clustering & ML pipeline
│   └── create_task4_notebook.py              # Builds the Task 4 Jupyter Notebook
├── notebooks/
│   └── 04_advanced_analytics_modeling.ipynb  # Executed notebook (stats + TS + clustering + ML)
├── models/
│   ├── profitability_classifier.joblib       # Trained Logistic Regression pipeline
│   └── profit_regressor.joblib               # Trained Linear Regression pipeline
├── reports/
│   ├── task4_metrics.json                    # Complete structured metrics output
│   ├── descriptive_statistics.csv            # Mean, median, mode, std dev, skewness, 95% CIs
│   ├── customer_clusters.csv                 # 700 customers assigned to 4 segments + PCA coords
│   ├── cluster_profiles.csv                  # Segment summary metrics
│   ├── stat_tests_summary.png                # 95% CIs & Category profitability chi-square visual
│   ├── ts_decomposition.png                  # Weekly time-series decomposition
│   ├── ts_sma_forecast.png                   # Weekly (SMA-4) & Monthly (SMA-3) forecasts
│   ├── clustering_elbow.png                  # Elbow method & Silhouette scores (K=2..8)
│   ├── clustering_pca_2d.png                 # 4-Cluster PCA 2D visualization
│   ├── model_classification_eval.png         # Logistic Regression confusion matrix & features
│   └── model_regression_eval.png             # Linear Regression actual vs. predicted & features
├── requirements.txt
└── README.md                                 # Task 4 documentation
```

---

## 🔬 Analytical Findings

### 1. Day 21–22: Statistical Analysis & Hypothesis Testing
- **Descriptive Statistics (`reports/descriptive_statistics.csv`):**
  - `sales`: Mean **\$1,251.76**, Median **\$954.74**, Std Dev **\$1,032.53**, Skewness **0.94**, 95% CI **[\$1,223.13, \$1,280.39]**
  - `profit`: Mean **\$106.52**, Median **\$77.69**, Std Dev **\$409.21**, Skewness **-1.31**, 95% CI **[\$95.18, \$117.87]**
  - `profit_margin_pct`: Mean **8.30%**, Median **15.00%**, 95% CI **[7.62%, 8.99%]**
- **Hypothesis Test 1 — Welch's t-test (Discount <=10% vs >10% Profit):**
  - Low/No Discount Mean: **\$260.61** vs. High Discount Mean: **-\$263.15**
  - `t = 42.70`, `p = 1.81e-283` (**Statistically Significant**, `p < 0.05`)
  - *Business Implication:* Discounts exceeding 10% systematically flip orders from profitable to loss-making.
- **Hypothesis Test 2 — Welch's t-test (Technology vs Furniture Profit):**
  - Technology Mean: **\$223.51** vs. Furniture Mean: **-\$14.69** (`t = 16.67`, `p = 6.54e-60`)
- **Hypothesis Test 3 & 4 — Chi-Square Tests of Independence:**
  - `category` vs `is_profitable`: `chi2 = 456.14`, `dof = 2`, `p = 8.94e-100`
  - `discount_band` vs `is_profitable`: `chi2 = 3151.01`, `dof = 4`, `p < 0.001`

### 2. Day 23–24: Time Series Analysis
- Resampled `order_date` (`2023-01-01` to `2024-11-30`) into **700 daily**, **101 weekly**, and **23 monthly** periods.
- Additive seasonal decomposition (`period = 13` weeks) extracted trend, quarterly seasonality, and residuals (`ts_decomposition.png`).
- **Simple Moving Average (SMA) Forecasts (`ts_sma_forecast.png`):**
  - 4-Week SMA: MAE **\$10,898.27**, RMSE **\$13,478.72**, Next-Week Forecast **\$60,495.01**
  - 3-Month SMA: MAE **\$25,397.45**, RMSE **\$33,054.91**, Next-Month Forecast **\$262,990.73**

### 3. Day 23–24: Customer Segmentation (K-Means + PCA)
Scaled 5 RFM+ features (`recency_days`, `frequency_orders`, `monetary_sales`, `total_profit`, `avg_discount`) across **700 customers** with `StandardScaler`, selected **K = 4** via the Elbow Method (`clustering_elbow.png`), and projected onto 2D PCA (**57.3%** explained variance, `clustering_pca_2d.png`):

| Cluster | Segment Label | Customers | Avg Sales | Avg Profit | Avg Discount | Avg Margin | Recommended Action |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | **Champions (High Value & Profit)** | 181 | \$11,073.50 | \$1,718.21 | 7.0% | 15.74% | VIP retention & early access to Tech releases |
| **3** | **Steady Core Loyalists** | 99 | \$9,818.87 | \$1,003.07 | 10.0% | 9.76% | Cross-sell high-margin Technology accessories |
| **1** | **Recent Mid-Spend Buyers** | 238 | \$6,885.65 | \$799.84 | 9.0% | 11.93% | Automated repeat-purchase bundles to grow AOV |
| **2** | **Discount-Eroded (Low Margin)** | 182 | \$9,031.03 | -\$373.94 | 18.0% | -4.27% | Cap promotional discounts & shift to value bundles |

### 4. Day 25–26: Predictive Modeling (80/20 Train-Test Split)
- **Logistic Regression (`is_profitable` classification):**
  - **Accuracy:** `100.00%` | **Precision:** `100.00%` | **Recall:** `100.00%` | **ROC-AUC:** `1.0000`
  - *(Note: Profitability in the dataset follows a sharp linear boundary defined by `discount` and `category`, allowing linear classification to cleanly separate loss-making vs. profitable orders.)*
  - **Top 3 Features:** `discount`, `category_Technology`, `category_Office Supplies`
- **Linear Regression (`profit` prediction):**
  - **R² Score:** `0.6103` | **MAE:** `\$166.32` | **RMSE:** `\$280.69`
  - **Top 3 Features:** `discount`, `category_Technology`, `sales`

---

## 🚀 Quickstart

```bash
python task-4/scripts/run_advanced_analytics.py
jupyter notebook task-4/notebooks/04_advanced_analytics_modeling.ipynb
```

---

## 📦 Deliverables & LinkedIn Post
- [x] Executed Jupyter Notebook with statistical tests, time series, clustering & models (`task-4/notebooks/04_advanced_analytics_modeling.ipynb`)
- [x] Saved models & metrics (`task-4/models/`, `task-4/reports/task4_metrics.json`)

### 📣 LinkedIn Post Deliverable
> Task 4 complete! Performed statistical hypothesis testing (t-test & chi-square), time series decomposition, customer segmentation (4 clusters via K-Means + PCA), and built Logistic & Linear Regression predictive models (100% classification accuracy, R² = 0.61 on profit). #DataScience #MachineLearning

---

## 👤 Author
**Rohit Kumar Verma**  
GitHub: [@rkv22](https://github.com/rkv22)
