# Power BI Desktop & Tableau Public Setup Guide (Task 3: Day 16–18)

This guide explains how to connect the cleaned, BI-ready dataset (`task-3/data/superstore_bi_ready.xlsx` or `.csv`) to **Power BI Desktop** (Windows) or **Tableau Public** (macOS & Windows), configure all 5 required chart types, add slicers/filters, and implement DAX calculated columns and measures.

> **Note for macOS Users:** Power BI Desktop runs natively on Windows (or via Parallels/VM on macOS). On macOS, **Tableau Public** (free) runs natively, and we also provide a live interactive Power BI–style web dashboard at `task-3/dashboards/executive_bi_dashboard.html` containing all 5 visuals, KPI cards, and interactive slicers.

---

## Step 1: Installation
- **Power BI Desktop (Free):** Download from [powerbi.microsoft.com/desktop](https://powerbi.microsoft.com/en-us/desktop/) or Microsoft Store.
- **Tableau Public (Free, macOS & Windows):** Download from [public.tableau.com](https://public.tableau.com/app/discover).

---

## Step 2: Connect to the Cleaned Dataset
1. Open **Power BI Desktop** > **Get Data** > **Excel Workbook** (select `task-3/data/superstore_bi_ready.xlsx` and load the **`Orders`** sheet) — *or* **Text/CSV** (`task-3/data/superstore_bi_ready.csv`).
2. In **Power Query Editor**, verify column data types:
   - `order_date`, `ship_date` → **Date**
   - `sales`, `profit`, `discount`, `profit_margin_pct` → **Decimal Number**
   - `quantity`, `shipping_days`, `order_year`, `order_month` → **Whole Number**
   - `state`, `state_code`, `region`, `country` → **Data Category: State or Province / Country** (in Power BI Model/Column tools for Map visuals).

---

## Step 3: Create DAX Calculated Columns & Measures
Copy the formulas directly from [`DAX_Measures_and_Columns.dax`](./DAX_Measures_and_Columns.dax):
- **Calculated Columns:** `Discount Tier`, `Profit Status`, `Shipping Speed Tier`, `Year Quarter Label`
- **Measures:** `Total Sales`, `Total Profit`, `Total Orders`, `Profit Margin %`, `Avg Discount %`, `Loss Order Rate %`, `Revenue Share %`, `YTD Sales`, `MoM Sales Growth %`

*(In Tableau Public, equivalent Calculated Fields are `IF [Profit] > 0 THEN "Profitable" ELSE "Loss-Making" END` and `SUM([Profit]) / SUM([Sales])`.)*

---

## Step 4: Build the 5 Core Visuals + KPI Cards
1. **KPI Cards (Top Row):** `Total Sales`, `Total Profit`, `Profit Margin %`, `Total Orders`, `Loss Order Rate %`
2. **Bar Chart:** Axis = `sub_category` (or `category`), Values = `Total Sales` & `Total Profit` (Clustered Bar Chart)
3. **Line Chart:** X-axis = `order_year_month` (sorted chronologically), Y-axis = `Total Sales` & `Total Profit`
4. **Pie / Donut Chart:** Legend = `segment`, Values = `Total Sales` (shows Consumer, Corporate, Home Office share)
5. **Filled / Choropleth Map:** Location = `state` (with `country` = United States), Color Saturation = `Total Profit`, Tooltips = `Total Sales`, `Profit Margin %`
6. **Matrix Visual:**
   - Rows: `region` > `category` > `sub_category`
   - Columns: `order_year`
   - Values: `Total Sales`, `Total Profit`, `Profit Margin %`, `Avg Discount %`
   - Enable conditional formatting (red/green data bars or background scale) on `Profit Margin %`.

---

## Step 5: Add Slicers & Cross-Filters
Add Slicer visuals at the top/left pane for interactive slicing across all charts:
- **Order Year** (`order_year`: 2023, 2024)
- **Region** (`region`: East, West, Central, South)
- **Category** (`category`: Technology, Office Supplies, Furniture)
- **Customer Segment** (`segment`: Consumer, Corporate, Home Office)
- **Ship Mode** (`ship_mode`: Same Day, First Class, Second Class, Standard Class)
