# Publishing & Shareable Link Guide (Day 19–20)

This guide explains how to publish your Task 3 Executive Dashboard to get a **public shareable link** for your LinkedIn post and portfolio.

---

## Option A: Publish to Tableau Public (Recommended on macOS & Windows)
1. Open **Tableau Public** (free desktop app).
2. Open the packaged workbook included in this repository:
   `task-3/dashboards/ApexPlanet_Superstore_Executive_Dashboard.twbx`
3. Verify the worksheets (`Sales Trend`, `Category Breakdown`, `Geographic Map`, `Top 10 Products`, `Top 10 Customers`) and `Executive Sales Dashboard`.
4. Click **File > Save to Tableau Public As...** and sign in to your Tableau Public account.
5. Once uploaded, copy the **Share Link** from your Tableau Public profile!

---

## Option B: Publish to Power BI Service (Windows)
1. Open **Power BI Desktop** and load `task-3/data/superstore_bi_ready.xlsx`.
2. Paste the DAX formulas from `task-3/powerbi/DAX_Measures_and_Columns.dax`.
3. Click **Home > Publish** → select **My Workspace** in **Power BI Service**.
4. In `app.powerbi.com`, open the report → **File > Embed report > Publish to web (public)** (or Share link) to generate your shareable URL.

---

## Option C: Instant Shareable Web Link via GitHub Pages (Zero Extra Software!)
Because `task-3/dashboards/executive_bi_dashboard.html` is a self-contained interactive BI dashboard with **6 KPI cards, 7 visuals, and live Date/Region/Category/Segment/Ship Mode filters**, you can get a live public URL directly from your GitHub repository:

1. Go to your GitHub repo: `https://github.com/rkv22/APEXPLANET-DATA-ANALYTICS-`
2. Open **Settings > Pages**.
3. Under **Build and deployment > Source**, select **Deploy from a branch** → Branch: `main`, Folder: `/ (root)` → Click **Save**.
4. Within ~60 seconds, your live interactive dashboard URL will be:
   `https://rkv22.github.io/APEXPLANET-DATA-ANALYTICS-/task-3/dashboards/executive_bi_dashboard.html`
