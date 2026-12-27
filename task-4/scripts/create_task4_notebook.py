"""
Notebook Builder Script for Task 4: Advanced Analytics (Basic).

Generates `task-4/notebooks/04_advanced_analytics_modeling.ipynb` covering:
1. Descriptive Statistics, Hypothesis Tests (t-test, chi-square) & 95% Confidence Intervals
2. Time Series Resampling, Seasonal Decomposition & Simple Moving Average Forecast
3. Customer Segmentation (StandardScaler, Elbow Method, K-Means K=4 & 2D PCA)
4. Predictive Modeling (Logistic Regression & Linear Regression, 80/20 Split, Top 3 Features)
"""

import json
from pathlib import Path

TASK4_DIR = Path(__file__).resolve().parent.parent
NOTEBOOK_PATH = TASK4_DIR / "notebooks" / "04_advanced_analytics_modeling.ipynb"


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
            "# ApexPlanet Data Analytics — Task 4: Advanced Analytics (Basic)\n"
            "**Timeline:** 6 Days | **Dataset:** Superstore Sales (`5,000` orders, `700` customers)\n\n"
            "---\n"
            "### Contents\n"
            "1. Statistical Analysis (Descriptive Stats, Hypothesis Tests, 95% Confidence Intervals)\n"
            "2. Time Series Analysis (Resampling, Seasonal Decomposition, Simple Moving Average Forecast)\n"
            "3. Customer Segmentation (StandardScaler, Elbow Method, K=4 K-Means, 2D PCA)\n"
            "4. Predictive Modeling (Logistic Regression & Linear Regression, 80/20 Split, Top 3 Features)\n"
            "5. Key Findings & Business Recommendations"
        ),
        md_cell("## 1. Setup & Data Ingestion"),
        code_cell(
            "import json\n"
            "from pathlib import Path\n\n"
            "import matplotlib.pyplot as plt\n"
            "import numpy as np\n"
            "import pandas as pd\n"
            "import seaborn as sns\n"
            "from scipy import stats\n"
            "from sklearn.cluster import KMeans\n"
            "from sklearn.decomposition import PCA\n"
            "from sklearn.linear_model import LinearRegression, LogisticRegression\n"
            "from sklearn.metrics import (\n"
            "    accuracy_score, classification_report, confusion_matrix,\n"
            "    mean_absolute_error, mean_squared_error, precision_score, r2_score, recall_score, silhouette_score\n"
            ")\n"
            "from sklearn.model_selection import train_test_split\n"
            "from sklearn.preprocessing import StandardScaler\n"
            "from statsmodels.tsa.seasonal import seasonal_decompose\n\n"
            "sns.set_theme(style='whitegrid')\n"
            "df = pd.read_csv('../../task-3/data/superstore_bi_ready.csv')\n"
            "df['order_date'] = pd.to_datetime(df['order_date'])\n"
            "print(f'Dataset loaded: {df.shape}')\n"
            "df.head(3)"
        ),
        md_cell("## 2. Day 21–22: Statistical Analysis\n### 2.1 Descriptive Statistics & 95% Confidence Intervals"),
        code_cell(
            "num_cols = ['sales', 'profit', 'quantity', 'discount', 'profit_margin_pct', 'shipping_days']\n"
            "rows = []\n"
            "for col in num_cols:\n"
            "    s = df[col].dropna()\n"
            "    ci_l, ci_h = stats.t.interval(0.95, df=len(s)-1, loc=s.mean(), scale=stats.sem(s))\n"
            "    rows.append({\n"
            "        'feature': col, 'mean': s.mean(), 'median': s.median(),\n"
            "        'mode': s.mode().iloc[0], 'std_dev': s.std(), 'skewness': s.skew(),\n"
            "        'ci_95_low': ci_l, 'ci_95_high': ci_h\n"
            "    })\n"
            "pd.DataFrame(rows).round(3)"
        ),
        md_cell("### 2.2 Hypothesis Testing (`t-test` & `chi-square`)"),
        code_cell(
            "# t-test 1: Low Discount (<=10%) vs High Discount (>10%) Profit\n"
            "low_d = df[df['discount'] <= 0.10]['profit']\n"
            "high_d = df[df['discount'] > 0.10]['profit']\n"
            "t_d, p_d = stats.ttest_ind(low_d, high_d, equal_var=False)\n"
            "print(f't-test (Discount <=10% vs >10% Profit): t={t_d:.4f}, p={p_d:.3e}')\n"
            "print(f'  Mean Profit (<=10%): ${low_d.mean():,.2f} | Mean Profit (>10%): ${high_d.mean():,.2f}')\n\n"
            "# t-test 2: Technology vs Furniture Profit\n"
            "tech_p = df[df['category'] == 'Technology']['profit']\n"
            "furn_p = df[df['category'] == 'Furniture']['profit']\n"
            "t_c, p_c = stats.ttest_ind(tech_p, furn_p, equal_var=False)\n"
            "print(f'\\nt-test (Technology vs Furniture Profit): t={t_c:.4f}, p={p_c:.3e}')\n"
            "print(f'  Mean Profit (Tech): ${tech_p.mean():,.2f} | Mean Profit (Furniture): ${furn_p.mean():,.2f}')\n\n"
            "# Chi-square test: Category vs Profitability\n"
            "ct = pd.crosstab(df['category'], df['is_profitable'])\n"
            "chi2, p_chi, dof, _ = stats.chi2_contingency(ct)\n"
            "print(f'\\nChi-Square (Category vs Profitability): chi2={chi2:.4f}, dof={dof}, p={p_chi:.3e}')\n"
            "ct"
        ),
        md_cell("## 3. Day 23–24: Time Series Analysis\nResampling daily/weekly/monthly, decomposing trend/seasonality/residuals, and building a Simple Moving Average (SMA) forecast."),
        code_cell(
            "ts = df.set_index('order_date').sort_index()['sales']\n"
            "weekly = ts.resample('W').sum()\n"
            "monthly = ts.resample('ME').sum()\n\n"
            "decomp = seasonal_decompose(weekly, model='additive', period=13)\n"
            "fig = decomp.plot()\n"
            "fig.set_size_inches(12, 8)\n"
            "plt.suptitle('Weekly Sales Time Series Decomposition (13-Week Cycle)', y=1.02, fontweight='bold')\n"
            "plt.tight_layout()\n"
            "plt.show()\n\n"
            "# 3-Month Simple Moving Average Forecast\n"
            "m_df = pd.DataFrame({'actual': monthly})\n"
            "m_df['sma_3'] = m_df['actual'].rolling(3).mean().shift(1)\n"
            "valid = m_df.dropna()\n"
            "print(f'Monthly 3-Period SMA MAE: ${mean_absolute_error(valid[\"actual\"], valid[\"sma_3\"]):,.2f}')\n"
            "print(f'Next Month Forecast (SMA-3): ${monthly.tail(3).mean():,.2f}')\n"
            "m_df.plot(figsize=(11, 4), marker='o', title='Monthly Sales vs 3-Month SMA Forecast')\n"
            "plt.ylabel('Sales ($)')\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        md_cell("## 4. Day 23–24: Customer Segmentation (K-Means Clustering + PCA)\nScaling customer RFM+ features, finding optimal K via Elbow Method, fitting 4 clusters, and visualizing with 2D PCA."),
        code_cell(
            "ref_date = df['order_date'].max() + pd.Timedelta(days=1)\n"
            "cust = df.groupby(['customer_id', 'customer_name'], as_index=False).agg(\n"
            "    recency_days=('order_date', lambda s: (ref_date - s.max()).days),\n"
            "    frequency_orders=('order_id', 'nunique'),\n"
            "    monetary_sales=('sales', 'sum'),\n"
            "    total_profit=('profit', 'sum'),\n"
            "    avg_discount=('discount', 'mean'),\n"
            ")\n"
            "feats = ['recency_days', 'frequency_orders', 'monetary_sales', 'total_profit', 'avg_discount']\n"
            "X_scaled = StandardScaler().fit_transform(cust[feats])\n\n"
            "inertias = [KMeans(n_clusters=k, random_state=42, n_init=10).fit(X_scaled).inertia_ for k in range(2, 9)]\n"
            "plt.figure(figsize=(7, 4))\n"
            "plt.plot(range(2, 9), inertias, marker='o')\n"
            "plt.axvline(4, color='red', linestyle='--', label='Optimal K=4')\n"
            "plt.title('Elbow Method for Optimal K')\n"
            "plt.xlabel('K')\n"
            "plt.ylabel('Inertia')\n"
            "plt.legend()\n"
            "plt.tight_layout()\n"
            "plt.show()"
        ),
        code_cell(
            "kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)\n"
            "cust['cluster'] = kmeans.fit_predict(X_scaled)\n"
            "pca = PCA(n_components=2, random_state=42)\n"
            "coords = pca.fit_transform(X_scaled)\n"
            "cust['pca_1'], cust['pca_2'] = coords[:, 0], coords[:, 1]\n\n"
            "plt.figure(figsize=(9, 5))\n"
            "sns.scatterplot(data=cust, x='pca_1', y='pca_2', hue='cluster', palette='Set1', s=60)\n"
            "plt.title('4 Customer Segments Visualized via 2D PCA', fontweight='bold')\n"
            "plt.tight_layout()\n"
            "plt.show()\n\n"
            "cust.groupby('cluster')[feats].mean().round(2)"
        ),
        md_cell("## 5. Day 25–26: Basic Predictive Modeling (80/20 Split)\n### 5.1 Logistic Regression (Classification: Predicting Order Profitability)"),
        code_cell(
            "model_df = df[['sales', 'quantity', 'discount', 'shipping_days', 'order_month', 'category', 'segment', 'region', 'ship_mode', 'profit', 'is_profitable']].copy()\n"
            "X = pd.get_dummies(model_df.drop(columns=['profit', 'is_profitable']), columns=['category', 'segment', 'region', 'ship_mode'], drop_first=True, dtype=float)\n"
            "y_cls = model_df['is_profitable'].astype(int)\n\n"
            "X_tr, X_te, y_tr, y_te = train_test_split(X, y_cls, test_size=0.20, random_state=42, stratify=y_cls)\n"
            "sc = StandardScaler()\n"
            "clf = LogisticRegression(max_iter=1000, random_state=42).fit(sc.fit_transform(X_tr), y_tr)\n"
            "y_pred = clf.predict(sc.transform(X_te))\n\n"
            "print(f'Accuracy : {accuracy_score(y_te, y_pred)*100:.2f}%')\n"
            "print(f'Precision: {precision_score(y_te, y_pred)*100:.2f}%')\n"
            "print(f'Recall   : {recall_score(y_te, y_pred)*100:.2f}%')\n"
            "print('\\nTop 3 Important Features:')\n"
            "imp_cls = pd.DataFrame({'feature': X.columns, 'abs_coef': np.abs(clf.coef_[0])}).sort_values('abs_coef', ascending=False)\n"
            "display(imp_cls.head(3))\n\n"
            "sns.heatmap(confusion_matrix(y_te, y_pred), annot=True, fmt='d', cmap='Blues')\n"
            "plt.title('Logistic Regression Confusion Matrix')\n"
            "plt.xlabel('Predicted')\n"
            "plt.ylabel('Actual')\n"
            "plt.show()"
        ),
        md_cell("### 5.2 Linear Regression (Numeric: Predicting Order Profit)"),
        code_cell(
            "y_reg = model_df['profit'].astype(float)\n"
            "Xr_tr, Xr_te, yr_tr, yr_te = train_test_split(X, y_reg, test_size=0.20, random_state=42)\n"
            "sc_r = StandardScaler()\n"
            "reg = LinearRegression().fit(sc_r.fit_transform(Xr_tr), yr_tr)\n"
            "yr_pred = reg.predict(sc_r.transform(Xr_te))\n\n"
            "print(f'R² Score: {r2_score(yr_te, yr_pred):.4f}')\n"
            "print(f'MAE     : ${mean_absolute_error(yr_te, yr_pred):,.2f}')\n"
            "print(f'RMSE    : ${np.sqrt(mean_squared_error(yr_te, yr_pred)):,.2f}')\n"
            "print('\\nTop 3 Important Features:')\n"
            "pd.DataFrame({'feature': X.columns, 'abs_coef': np.abs(reg.coef_)}).sort_values('abs_coef', ascending=False).head(3)"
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
    print(f"[+] Task 4 Notebook generated at {NOTEBOOK_PATH}")


if __name__ == "__main__":
    build_notebook()
