"""
Task 4: Advanced Analytics Pipeline (Statistics, Time Series, Clustering, Predictive Modeling).

Executes:
1. Descriptive Statistics, Hypothesis Testing (t-test, chi-square) & 95% Confidence Intervals
2. Time Series Resampling (Daily/Weekly/Monthly), Seasonal Decomposition & SMA Forecast
3. Customer Segmentation using StandardScaler, Elbow Method, K-Means (K=4) & 2D PCA
4. Predictive Modeling (Logistic Regression & Linear Regression, 80/20 split) + Feature Importance

Saves charts to `task-4/reports/`, trained models to `task-4/models/`, and metrics JSON.
"""

import json
from pathlib import Path

import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from scipy import stats
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    mean_absolute_error,
    mean_squared_error,
    precision_score,
    r2_score,
    recall_score,
    roc_auc_score,
    silhouette_score,
)
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from statsmodels.tsa.seasonal import seasonal_decompose

SCRIPT_DIR = Path(__file__).resolve().parent
TASK4_DIR = SCRIPT_DIR.parent
REPO_ROOT = TASK4_DIR.parent

DATA_CSV = REPO_ROOT / "task-3" / "data" / "superstore_bi_ready.csv"
REPORTS_DIR = TASK4_DIR / "reports"
MODELS_DIR = TASK4_DIR / "models"


def run_statistical_analysis(df: pd.DataFrame) -> dict:
    print("[1/4] Running Statistical Analysis...")
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    sns.set_theme(style="whitegrid")

    # Descriptive statistics
    num_cols = ["sales", "profit", "quantity", "discount", "profit_margin_pct", "shipping_days"]
    desc_rows = []
    for col in num_cols:
        s = df[col].dropna()
        mode_val = float(s.mode().iloc[0]) if not s.mode().empty else np.nan
        ci_low, ci_high = stats.t.interval(0.95, df=len(s) - 1, loc=s.mean(), scale=stats.sem(s))
        desc_rows.append({
            "feature": col,
            "mean": round(float(s.mean()), 4),
            "median": round(float(s.median()), 4),
            "mode": round(mode_val, 4),
            "std_dev": round(float(s.std()), 4),
            "skewness": round(float(s.skew()), 4),
            "ci_95_low": round(float(ci_low), 4),
            "ci_95_high": round(float(ci_high), 4),
        })
    desc_df = pd.DataFrame(desc_rows)
    desc_df.to_csv(REPORTS_DIR / "descriptive_statistics.csv", index=False)

    # Hypothesis Test 1: Independent t-test (Low Discount <=10% vs High Discount >10% Profit)
    low_disc_profit = df[df["discount"] <= 0.10]["profit"]
    high_disc_profit = df[df["discount"] > 0.10]["profit"]
    t_stat_disc, p_val_disc = stats.ttest_ind(low_disc_profit, high_disc_profit, equal_var=False)

    # Hypothesis Test 2: Independent t-test (Technology vs Furniture Profit)
    tech_profit = df[df["category"] == "Technology"]["profit"]
    furn_profit = df[df["category"] == "Furniture"]["profit"]
    t_stat_cat, p_val_cat = stats.ttest_ind(tech_profit, furn_profit, equal_var=False)

    # Hypothesis Test 3: Chi-Square test (Category vs Is_Profitable)
    ct_cat_prof = pd.crosstab(df["category"], df["is_profitable"])
    chi2_cat, p_chi_cat, dof_cat, _ = stats.chi2_contingency(ct_cat_prof)

    # Hypothesis Test 4: Chi-Square test (Discount Band vs Is_Profitable)
    ct_disc_prof = pd.crosstab(df["discount_band"], df["is_profitable"])
    chi2_disc, p_chi_disc, dof_disc, _ = stats.chi2_contingency(ct_disc_prof)

    # Category 95% Confidence Intervals for Profit
    cat_ci = []
    for cat, grp in df.groupby("category"):
        s = grp["profit"]
        low, high = stats.t.interval(0.95, df=len(s) - 1, loc=s.mean(), scale=stats.sem(s))
        cat_ci.append({
            "category": cat,
            "n": int(len(s)),
            "mean_profit": round(float(s.mean()), 2),
            "ci_95_low": round(float(low), 2),
            "ci_95_high": round(float(high), 2),
        })
    cat_ci_df = pd.DataFrame(cat_ci)

    # Visual: Confidence Intervals & Profitability Contingency
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    axes[0].errorbar(
        cat_ci_df["category"],
        cat_ci_df["mean_profit"],
        yerr=[
            cat_ci_df["mean_profit"] - cat_ci_df["ci_95_low"],
            cat_ci_df["ci_95_high"] - cat_ci_df["mean_profit"],
        ],
        fmt="o",
        capsize=8,
        markersize=9,
        color="#1d4ed8",
        ecolor="#64748b",
        elinewidth=2,
    )
    axes[0].axhline(0, color="#ef4444", linestyle="--", linewidth=1)
    axes[0].set_title("95% Confidence Interval of Mean Profit by Category", fontsize=12, fontweight="bold")
    axes[0].set_ylabel("Mean Profit per Order ($)")

    prop_df = pd.crosstab(df["category"], df["is_profitable"], normalize="index") * 100
    prop_df.plot(kind="bar", stacked=True, color=["#ef4444", "#10b981"], ax=axes[1])
    axes[1].set_title(f"Profitability Split by Category (Chi2={chi2_cat:.1f}, p={p_chi_cat:.2e})", fontsize=12, fontweight="bold")
    axes[1].set_ylabel("Share of Orders (%)")
    axes[1].set_xticklabels(prop_df.index, rotation=0)
    axes[1].legend(["Loss-Making", "Profitable"], loc="lower right")

    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "stat_tests_summary.png", dpi=300)
    plt.close()

    return {
        "descriptive_stats": desc_rows,
        "category_profit_ci_95": cat_ci,
        "ttest_discount_profit": {
            "low_disc_mean": round(float(low_disc_profit.mean()), 2),
            "high_disc_mean": round(float(high_disc_profit.mean()), 2),
            "t_statistic": round(float(t_stat_disc), 4),
            "p_value": float(p_val_disc),
            "significant_0_05": bool(p_val_disc < 0.05),
        },
        "ttest_tech_vs_furn_profit": {
            "tech_mean": round(float(tech_profit.mean()), 2),
            "furn_mean": round(float(furn_profit.mean()), 2),
            "t_statistic": round(float(t_stat_cat), 4),
            "p_value": float(p_val_cat),
            "significant_0_05": bool(p_val_cat < 0.05),
        },
        "chi2_category_vs_profitable": {
            "chi2_statistic": round(float(chi2_cat), 4),
            "dof": int(dof_cat),
            "p_value": float(p_chi_cat),
            "significant_0_05": bool(p_chi_cat < 0.05),
        },
        "chi2_discount_band_vs_profitable": {
            "chi2_statistic": round(float(chi2_disc), 4),
            "dof": int(dof_disc),
            "p_value": float(p_chi_disc),
            "significant_0_05": bool(p_chi_disc < 0.05),
        },
    }


def run_time_series_analysis(df: pd.DataFrame) -> dict:
    print("[2/4] Running Time Series Analysis...")
    ts_df = df.copy()
    ts_df["order_date"] = pd.to_datetime(ts_df["order_date"])
    ts_df = ts_df.set_index("order_date").sort_index()

    daily_sales = ts_df["sales"].resample("D").sum()
    weekly_sales = ts_df["sales"].resample("W").sum()
    monthly_sales = ts_df["sales"].resample("ME").sum()

    # Seasonal decomposition on weekly series (period=13 weeks ~ 1 quarter, or period=6 on monthly)
    # Using period=13 on ~100 weekly points captures quarterly seasonality cleanly
    decomp = seasonal_decompose(weekly_sales, model="additive", period=13)

    fig, axes = plt.subplots(4, 1, figsize=(13, 10), sharex=True)
    decomp.observed.plot(ax=axes[0], color="#1d4ed8", title="Observed Weekly Sales ($)")
    decomp.trend.plot(ax=axes[1], color="#10b981", title="Trend Component")
    decomp.seasonal.plot(ax=axes[2], color="#f59e0b", title="Seasonal Component (13-Week Cycle)")
    decomp.resid.plot(ax=axes[3], color="#64748b", title="Residuals")
    plt.suptitle("Time Series Decomposition of Weekly Superstore Sales", fontsize=14, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "ts_decomposition.png", dpi=300, bbox_inches="tight")
    plt.close()

    # Simple Moving Average (SMA-4 weeks & SMA-3 months) Forecast
    weekly_df = pd.DataFrame({"actual": weekly_sales})
    weekly_df["sma_4"] = weekly_df["actual"].rolling(window=4).mean().shift(1)
    valid_w = weekly_df.dropna()
    mae_w = mean_absolute_error(valid_w["actual"], valid_w["sma_4"])
    rmse_w = float(np.sqrt(mean_squared_error(valid_w["actual"], valid_w["sma_4"])))
    next_week_forecast = float(weekly_sales.tail(4).mean())

    monthly_df = pd.DataFrame({"actual": monthly_sales})
    monthly_df["sma_3"] = monthly_df["actual"].rolling(window=3).mean().shift(1)
    valid_m = monthly_df.dropna()
    mae_m = mean_absolute_error(valid_m["actual"], valid_m["sma_3"])
    rmse_m = float(np.sqrt(mean_squared_error(valid_m["actual"], valid_m["sma_3"])))
    next_month_forecast = float(monthly_sales.tail(3).mean())

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
    ax1.plot(weekly_df.index, weekly_df["actual"], label="Actual Weekly Sales", color="#94a3b8", alpha=0.8)
    ax1.plot(weekly_df.index, weekly_df["sma_4"], label="4-Week SMA Forecast", color="#1d4ed8", linewidth=2)
    ax1.set_title(f"Weekly Sales & 4-Week SMA Forecast (MAE=${mae_w:,.0f})", fontsize=12, fontweight="bold")
    ax1.set_ylabel("Sales ($)")
    ax1.legend()

    ax2.plot(monthly_df.index, monthly_df["actual"], marker="o", label="Actual Monthly Sales", color="#0f172a")
    ax2.plot(monthly_df.index, monthly_df["sma_3"], marker="s", linestyle="--", label="3-Month SMA Forecast", color="#10b981", linewidth=2)
    ax2.set_title(f"Monthly Sales & 3-Month SMA Forecast (MAE=${mae_m:,.0f})", fontsize=12, fontweight="bold")
    ax2.set_ylabel("Sales ($)")
    ax2.tick_params(axis="x", rotation=35)
    ax2.legend()

    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "ts_sma_forecast.png", dpi=300)
    plt.close()

    return {
        "daily_points": int(len(daily_sales)),
        "weekly_points": int(len(weekly_sales)),
        "monthly_points": int(len(monthly_sales)),
        "weekly_sma4_mae": round(float(mae_w), 2),
        "weekly_sma4_rmse": round(rmse_w, 2),
        "next_week_sma4_forecast": round(next_week_forecast, 2),
        "monthly_sma3_mae": round(float(mae_m), 2),
        "monthly_sma3_rmse": round(rmse_m, 2),
        "next_month_sma3_forecast": round(next_month_forecast, 2),
    }


def run_customer_segmentation(df: pd.DataFrame) -> dict:
    print("[3/4] Running Customer Segmentation (K-Means + PCA)...")
    work = df.copy()
    work["order_date"] = pd.to_datetime(work["order_date"])
    ref_date = work["order_date"].max() + pd.Timedelta(days=1)

    cust = (
        work.groupby(["customer_id", "customer_name"], as_index=False)
        .agg(
            recency_days=("order_date", lambda s: (ref_date - s.max()).days),
            frequency_orders=("order_id", "nunique"),
            monetary_sales=("sales", "sum"),
            total_profit=("profit", "sum"),
            avg_discount=("discount", "mean"),
        )
    )
    cust["profit_margin_pct"] = (cust["total_profit"] / cust["monetary_sales"] * 100).round(2)

    features = ["recency_days", "frequency_orders", "monetary_sales", "total_profit", "avg_discount"]
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(cust[features])

    # Elbow Method & Silhouette Score for K = 2..8
    k_range = list(range(2, 9))
    inertias = []
    silhouettes = []
    for k in k_range:
        km = KMeans(n_clusters=k, random_state=42, n_init=10)
        labels = km.fit_predict(X_scaled)
        inertias.append(float(km.inertia_))
        silhouettes.append(float(silhouette_score(X_scaled, labels)))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.8))
    ax1.plot(k_range, inertias, marker="o", linewidth=2, color="#1d4ed8")
    ax1.axvline(4, color="#ef4444", linestyle="--", label="Selected K=4")
    ax1.set_title("Elbow Method for Optimal K", fontsize=12, fontweight="bold")
    ax1.set_xlabel("Number of Clusters (K)")
    ax1.set_ylabel("Inertia (Within-Cluster SSE)")
    ax1.legend()

    ax2.plot(k_range, silhouettes, marker="s", linewidth=2, color="#10b981")
    ax2.axvline(4, color="#ef4444", linestyle="--", label="K=4")
    ax2.set_title("Silhouette Score across K", fontsize=12, fontweight="bold")
    ax2.set_xlabel("Number of Clusters (K)")
    ax2.set_ylabel("Silhouette Score")
    ax2.legend()
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "clustering_elbow.png", dpi=300)
    plt.close()

    # Final K=4 Clustering
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    cust["cluster"] = kmeans.fit_predict(X_scaled)

    # PCA 2D projection
    pca = PCA(n_components=2, random_state=42)
    pca_coords = pca.fit_transform(X_scaled)
    cust["pca_1"] = pca_coords[:, 0]
    cust["pca_2"] = pca_coords[:, 1]

    # Profile clusters and assign meaningful names
    profile = (
        cust.groupby("cluster", as_index=False)
        .agg(
            customer_count=("customer_id", "count"),
            avg_recency_days=("recency_days", "mean"),
            avg_orders=("frequency_orders", "mean"),
            avg_sales=("monetary_sales", "mean"),
            avg_profit=("total_profit", "mean"),
            avg_discount=("avg_discount", "mean"),
            avg_margin_pct=("profit_margin_pct", "mean"),
        )
        .round(2)
    )

    # Deterministic descriptive labels based on cluster traits
    sorted_by_profit = profile.sort_values("avg_profit", ascending=False)["cluster"].tolist()
    name_map = {}
    labels_by_rank = [
        "Champions (High Value & Profit)",
        "Steady Core Loyalists",
        "Recent Mid-Spend Buyers",
        "Discount-Eroded (Low Margin)",
    ]
    for cid, label in zip(sorted_by_profit, labels_by_rank):
        name_map[cid] = label

    profile["segment_label"] = profile["cluster"].map(name_map)
    cust["segment_label"] = cust["cluster"].map(name_map)
    cust.to_csv(REPORTS_DIR / "customer_clusters.csv", index=False)
    profile.to_csv(REPORTS_DIR / "cluster_profiles.csv", index=False)

    plt.figure(figsize=(10, 6))
    sns.scatterplot(
        data=cust,
        x="pca_1",
        y="pca_2",
        hue="segment_label",
        palette="Set1",
        s=65,
        alpha=0.82,
    )
    var_exp = pca.explained_variance_ratio_ * 100
    plt.title(
        f"Customer Segmentation (K=4) via PCA (Explained Variance: {var_exp[0]:.1f}% + {var_exp[1]:.1f}%)",
        fontsize=13,
        fontweight="bold",
    )
    plt.xlabel(f"PCA Component 1 ({var_exp[0]:.1f}%)")
    plt.ylabel(f"PCA Component 2 ({var_exp[1]:.1f}%)")
    plt.legend(title="Customer Segment", frameon=True)
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "clustering_pca_2d.png", dpi=300)
    plt.close()

    return {
        "n_customers": int(len(cust)),
        "optimal_k": 4,
        "silhouette_k4": round(float(silhouettes[k_range.index(4)]), 4),
        "pca_variance_explained_pct": [round(float(v), 2) for v in var_exp],
        "cluster_profiles": profile.to_dict(orient="records"),
    }


def run_predictive_models(df: pd.DataFrame) -> dict:
    print("[4/4] Running Predictive Modeling (Logistic & Linear Regression)...")
    MODELS_DIR.mkdir(parents=True, exist_ok=True)

    # Feature engineering for prediction (avoid target leakage: do NOT include profit or profit_margin_pct!)
    model_df = df[
        ["sales", "quantity", "discount", "shipping_days", "order_month", "category", "segment", "region", "ship_mode", "profit", "is_profitable"]
    ].copy()

    cat_cols = ["category", "segment", "region", "ship_mode"]
    X = pd.get_dummies(model_df.drop(columns=["profit", "is_profitable"]), columns=cat_cols, drop_first=True, dtype=float)
    y_cls = model_df["is_profitable"].astype(int)
    y_reg = model_df["profit"].astype(float)

    # 80/20 split
    X_train_c, X_test_c, y_train_c, y_test_c = train_test_split(
        X, y_cls, test_size=0.20, random_state=42, stratify=y_cls
    )
    scaler_c = StandardScaler()
    X_train_cs = scaler_c.fit_transform(X_train_c)
    X_test_cs = scaler_c.transform(X_test_c)

    clf = LogisticRegression(max_iter=1000, random_state=42)
    clf.fit(X_train_cs, y_train_c)
    y_pred_c = clf.predict(X_test_cs)
    y_prob_c = clf.predict_proba(X_test_cs)[:, 1]

    acc = accuracy_score(y_test_c, y_pred_c)
    prec = precision_score(y_test_c, y_pred_c)
    rec = recall_score(y_test_c, y_pred_c)
    roc = roc_auc_score(y_test_c, y_prob_c)
    cm = confusion_matrix(y_test_c, y_pred_c)

    cls_importance = pd.DataFrame({
        "feature": X.columns,
        "abs_coef": np.abs(clf.coef_[0]),
        "coef": clf.coef_[0],
    }).sort_values("abs_coef", ascending=False)

    # Linear Regression for Numeric Profit Prediction
    X_train_r, X_test_r, y_train_r, y_test_r = train_test_split(
        X, y_reg, test_size=0.20, random_state=42
    )
    scaler_r = StandardScaler()
    X_train_rs = scaler_r.fit_transform(X_train_r)
    X_test_rs = scaler_r.transform(X_test_r)

    reg = LinearRegression()
    reg.fit(X_train_rs, y_train_r)
    y_pred_r = reg.predict(X_test_rs)

    r2 = r2_score(y_test_r, y_pred_r)
    mae = mean_absolute_error(y_test_r, y_pred_r)
    rmse = float(np.sqrt(mean_squared_error(y_test_r, y_pred_r)))

    reg_importance = pd.DataFrame({
        "feature": X.columns,
        "abs_coef": np.abs(reg.coef_),
        "coef": reg.coef_,
    }).sort_values("abs_coef", ascending=False)

    # Save trained models
    joblib.dump({"model": clf, "scaler": scaler_c, "features": list(X.columns)}, MODELS_DIR / "profitability_classifier.joblib")
    joblib.dump({"model": reg, "scaler": scaler_r, "features": list(X.columns)}, MODELS_DIR / "profit_regressor.joblib")

    # Visual 1: Classification Confusion Matrix + Top Features
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", cbar=False, ax=axes[0],
                xticklabels=["Loss-Making", "Profitable"], yticklabels=["Loss-Making", "Profitable"])
    axes[0].set_title(f"Logistic Regression Confusion Matrix\n(Accuracy={acc*100:.2f}%, Precision={prec*100:.2f}%, Recall={rec*100:.2f}%)",
                      fontsize=11.5, fontweight="bold")
    axes[0].set_xlabel("Predicted")
    axes[0].set_ylabel("Actual")

    top8_c = cls_importance.head(8).sort_values("abs_coef", ascending=True)
    axes[1].barh(top8_c["feature"], top8_c["abs_coef"], color="#2563eb")
    axes[1].set_title("Top Features Predicting Profitability (|Std. Coef|)", fontsize=11.5, fontweight="bold")
    axes[1].set_xlabel("Standardized Coefficient Magnitude")
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "model_classification_eval.png", dpi=300)
    plt.close()

    # Visual 2: Linear Regression Actual vs Predicted + Top Features
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].scatter(y_test_r, y_pred_r, alpha=0.45, color="#10b981", edgecolors="white", linewidth=0.3)
    lims = [min(y_test_r.min(), y_pred_r.min()), max(y_test_r.max(), y_pred_r.max())]
    axes[0].plot(lims, lims, "r--", linewidth=1.5, label="Ideal Fit (y=x)")
    axes[0].set_title(f"Linear Regression: Actual vs. Predicted Profit\n(R²={r2:.3f}, MAE=${mae:,.2f}, RMSE=${rmse:,.2f})",
                      fontsize=11.5, fontweight="bold")
    axes[0].set_xlabel("Actual Profit ($)")
    axes[0].set_ylabel("Predicted Profit ($)")
    axes[0].legend()

    top8_r = reg_importance.head(8).sort_values("abs_coef", ascending=True)
    axes[1].barh(top8_r["feature"], top8_r["abs_coef"], color="#0d9488")
    axes[1].set_title("Top Features Driving Profit Amount (|Std. Coef|)", fontsize=11.5, fontweight="bold")
    axes[1].set_xlabel("Standardized Coefficient Magnitude")
    plt.tight_layout()
    plt.savefig(REPORTS_DIR / "model_regression_eval.png", dpi=300)
    plt.close()

    return {
        "logistic_regression": {
            "accuracy": round(float(acc), 4),
            "precision": round(float(prec), 4),
            "recall": round(float(rec), 4),
            "roc_auc": round(float(roc), 4),
            "confusion_matrix": cm.tolist(),
            "top_3_features": cls_importance.head(3).to_dict(orient="records"),
        },
        "linear_regression": {
            "r2_score": round(float(r2), 4),
            "mae": round(float(mae), 2),
            "rmse": round(rmse, 2),
            "top_3_features": reg_importance.head(3).to_dict(orient="records"),
        },
    }


def main() -> None:
    df = pd.read_csv(DATA_CSV)
    metrics = {
        "dataset_rows": int(len(df)),
        "statistics": run_statistical_analysis(df),
        "time_series": run_time_series_analysis(df),
        "clustering": run_customer_segmentation(df),
        "predictive_models": run_predictive_models(df),
    }

    out_json = REPORTS_DIR / "task4_metrics.json"
    out_json.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(f"\n[+] All Task 4 analytics complete! Metrics saved to {out_json}")
    print(f"    - Logistic Regression Accuracy: {metrics['predictive_models']['logistic_regression']['accuracy']*100:.2f}%")
    print(f"    - Linear Regression R²: {metrics['predictive_models']['linear_regression']['r2_score']:.4f}")


if __name__ == "__main__":
    main()
