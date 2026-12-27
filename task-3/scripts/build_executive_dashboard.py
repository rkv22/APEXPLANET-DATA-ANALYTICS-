"""
Interactive Executive BI Dashboard Builder for Task 3 (Day 19-20).

Embeds all 5,000 cleaned Superstore records into a standalone interactive HTML dashboard
(`task-3/dashboards/executive_bi_dashboard.html`) featuring:
- Interactive Filter Panel: Date Range (Start/End Date), Region, Category, Segment, Ship Mode
- 6 Dynamic KPI Cards: Total Sales, Total Profit, Profit Margin %, Unique Customers, Total Orders, Loss Order Rate %
- 7 Core Executive Visuals:
  1. Sales & Profit Trend (Line Chart)
  2. Category Breakdown (Donut Chart)
  3. Sub-Category Sales vs. Profit (Bar Chart)
  4. Geographic Map (US State Choropleth Map)
  5. Top 10 Products by Sales (Horizontal Bar Chart)
  6. Top 10 Customers by Spend (Horizontal Bar Chart)
  7. Category & Sub-Category Performance Matrix (Interactive Table)
"""

import json
from pathlib import Path
import pandas as pd

SCRIPT_DIR = Path(__file__).resolve().parent
TASK3_DIR = SCRIPT_DIR.parent
DATA_CSV = TASK3_DIR / "data" / "superstore_bi_ready.csv"
OUT_HTML = TASK3_DIR / "dashboards" / "executive_bi_dashboard.html"


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>ApexPlanet Executive BI Dashboard — Superstore Sales (Task 3)</title>
  <script src="https://cdn.plot.ly/plotly-2.27.0.min.js"></script>
  <style>
    :root {
      --bg: #f1f5f9;
      --surface: #ffffff;
      --navy: #0f172a;
      --primary: #1d4ed8;
      --teal: #0d9488;
      --green: #10b981;
      --red: #ef4444;
      --amber: #f59e0b;
      --purple: #7c3aed;
      --border: #e2e8f0;
      --muted: #64748b;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }
    body { background: var(--bg); color: var(--navy); padding: 20px; }
    .topbar {
      display: flex; flex-wrap: wrap; justify-content: space-between; align-items: center;
      background: linear-gradient(135deg, #0f172a, #1e3a8a); color: #fff;
      padding: 18px 24px; border-radius: 12px; margin-bottom: 16px;
      box-shadow: 0 4px 12px rgba(15, 23, 42, 0.15);
    }
    .topbar h1 { font-size: 22px; font-weight: 700; }
    .topbar p { font-size: 13px; color: #cbd5e1; margin-top: 3px; }
    .badge { background: rgba(255,255,255,0.16); padding: 6px 14px; border-radius: 999px; font-size: 12px; font-weight: 600; }

    .slicers {
      display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 12px;
      background: var(--surface); padding: 14px 18px; border-radius: 10px;
      border: 1px solid var(--border); margin-bottom: 16px; align-items: end;
    }
    .slicer-group label { display: block; font-size: 11px; font-weight: 700; text-transform: uppercase; color: var(--muted); margin-bottom: 5px; }
    .slicer-group select, .slicer-group input {
      width: 100%; padding: 7px 10px; border-radius: 7px; border: 1px solid #cbd5e1;
      background: #f8fafc; font-size: 13px; color: var(--navy);
    }
    .reset-btn {
      width: 100%; padding: 9px 14px; border: none; border-radius: 7px; background: var(--primary);
      color: #fff; font-weight: 600; font-size: 13px; cursor: pointer;
    }
    .reset-btn:hover { background: #1e40af; }

    .kpi-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(175px, 1fr)); gap: 12px; margin-bottom: 16px; }
    .kpi-card {
      background: var(--surface); padding: 15px 16px; border-radius: 10px;
      border: 1px solid var(--border); border-left: 4px solid var(--primary);
      box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    .kpi-card.green { border-left-color: var(--green); }
    .kpi-card.amber { border-left-color: var(--amber); }
    .kpi-card.purple { border-left-color: var(--purple); }
    .kpi-card.teal { border-left-color: var(--teal); }
    .kpi-card.red { border-left-color: var(--red); }
    .kpi-label { font-size: 11px; text-transform: uppercase; color: var(--muted); font-weight: 700; letter-spacing: 0.4px; }
    .kpi-val { font-size: 22px; font-weight: 800; margin-top: 5px; color: var(--navy); }
    .kpi-sub { font-size: 11.5px; color: var(--muted); margin-top: 3px; }

    .charts-grid { display: grid; grid-template-columns: repeat(12, 1fr); gap: 16px; }
    .card {
      background: var(--surface); padding: 16px; border-radius: 10px;
      border: 1px solid var(--border); box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    }
    .card h2 { font-size: 14.5px; font-weight: 700; color: var(--navy); margin-bottom: 8px; }
    .col-7 { grid-column: span 7; }
    .col-5 { grid-column: span 5; }
    .col-6 { grid-column: span 6; }
    .col-12 { grid-column: span 12; }
    @media (max-width: 1000px) {
      .col-7, .col-5, .col-6 { grid-column: span 12; }
    }

    .matrix-wrap { overflow-x: auto; max-height: 390px; }
    table.matrix { width: 100%; border-collapse: collapse; font-size: 12.5px; }
    table.matrix th, table.matrix td { padding: 8px 10px; border-bottom: 1px solid var(--border); text-align: right; }
    table.matrix th:first-child, table.matrix td:first-child,
    table.matrix th:nth-child(2), table.matrix td:nth-child(2) { text-align: left; }
    table.matrix thead th { background: #f8fafc; position: sticky; top: 0; font-weight: 700; color: #334155; }
    table.matrix tr.cat-total { background: #eff6ff; font-weight: 700; }
    .pos { color: #059669; font-weight: 600; }
    .neg { color: #dc2626; font-weight: 600; }

    footer { text-align: center; margin-top: 20px; font-size: 12px; color: var(--muted); }
  </style>
</head>
<body>
  <div class="topbar">
    <div>
      <h1>ApexPlanet Executive BI Dashboard (Task 3)</h1>
      <p>Interactive Sales, Customer, Product &amp; Geographic Analytics — 7 Visuals + Live Filter Panel</p>
    </div>
    <div class="badge" id="recordBadge">5,000 Orders Loaded</div>
  </div>

  <div class="slicers">
    <div class="slicer-group">
      <label for="fStartDate">Start Date</label>
      <input type="date" id="fStartDate" value="2023-01-01" min="2023-01-01" max="2024-11-30" />
    </div>
    <div class="slicer-group">
      <label for="fEndDate">End Date</label>
      <input type="date" id="fEndDate" value="2024-11-30" min="2023-01-01" max="2024-11-30" />
    </div>
    <div class="slicer-group">
      <label for="fRegion">Region</label>
      <select id="fRegion"><option value="ALL">All Regions</option></select>
    </div>
    <div class="slicer-group">
      <label for="fCategory">Category</label>
      <select id="fCategory"><option value="ALL">All Categories</option></select>
    </div>
    <div class="slicer-group">
      <label for="fSegment">Segment</label>
      <select id="fSegment"><option value="ALL">All Segments</option></select>
    </div>
    <div class="slicer-group">
      <label for="fShip">Ship Mode</label>
      <select id="fShip"><option value="ALL">All Ship Modes</option></select>
    </div>
    <div>
      <button class="reset-btn" id="resetBtn">Reset Filters</button>
    </div>
  </div>

  <div class="kpi-grid">
    <div class="kpi-card">
      <div class="kpi-label">Total Sales</div>
      <div class="kpi-val" id="kpiSales">$0</div>
      <div class="kpi-sub" id="kpiUnits">0 units sold</div>
    </div>
    <div class="kpi-card green">
      <div class="kpi-label">Total Profit</div>
      <div class="kpi-val" id="kpiProfit">$0</div>
      <div class="kpi-sub" id="kpiAov">Avg Order: $0</div>
    </div>
    <div class="kpi-card amber">
      <div class="kpi-label">Profit Margin %</div>
      <div class="kpi-val" id="kpiMargin">0.0%</div>
      <div class="kpi-sub" id="kpiDisc">Avg Discount: 0.0%</div>
    </div>
    <div class="kpi-card purple">
      <div class="kpi-label">Total Customers</div>
      <div class="kpi-val" id="kpiCustomers">0</div>
      <div class="kpi-sub">Unique active buyers</div>
    </div>
    <div class="kpi-card teal">
      <div class="kpi-label">Total Orders</div>
      <div class="kpi-val" id="kpiOrders">0</div>
      <div class="kpi-sub">Completed orders</div>
    </div>
    <div class="kpi-card red">
      <div class="kpi-label">Loss Order Rate %</div>
      <div class="kpi-val" id="kpiLossRate">0.0%</div>
      <div class="kpi-sub" id="kpiLossCount">0 loss-making orders</div>
    </div>
  </div>

  <div class="charts-grid">
    <div class="card col-7">
      <h2>1. Sales &amp; Profit Trend (Line Chart)</h2>
      <div id="lineChart" style="height: 340px;"></div>
    </div>
    <div class="card col-5">
      <h2>2. Category Breakdown (Donut Chart)</h2>
      <div id="donutChart" style="height: 340px;"></div>
    </div>

    <div class="card col-6">
      <h2>3. Sub-Category Sales vs. Profit (Bar Chart)</h2>
      <div id="barChart" style="height: 370px;"></div>
    </div>
    <div class="card col-6">
      <h2>4. Geographic Performance Map (US States)</h2>
      <div id="mapChart" style="height: 370px;"></div>
    </div>

    <div class="card col-6">
      <h2>5. Top 10 Products by Total Sales</h2>
      <div id="topProductsChart" style="height: 380px;"></div>
    </div>
    <div class="card col-6">
      <h2>6. Top 10 Customers by Total Spend</h2>
      <div id="topCustomersChart" style="height: 380px;"></div>
    </div>

    <div class="card col-12">
      <h2>7. Category &amp; Sub-Category Performance Matrix (2023 vs. 2024)</h2>
      <div class="matrix-wrap">
        <table class="matrix" id="matrixTable">
          <thead>
            <tr>
              <th>Category</th>
              <th>Sub-Category</th>
              <th>Orders</th>
              <th>Units</th>
              <th>2023 Sales</th>
              <th>2024 Sales</th>
              <th>Total Sales</th>
              <th>Total Profit</th>
              <th>Margin %</th>
              <th>Avg Discount</th>
            </tr>
          </thead>
          <tbody></tbody>
        </table>
      </div>
    </div>
  </div>

  <footer>
    ApexPlanet Data Analytics — Task 3: Executive BI Dashboard | Built by Rohit Kumar Verma (@rkv22)
  </footer>

  <script>
    const RAW_DATA = __DATA_JSON__;

    const fmtCurrency = (v) => (v < 0 ? "-$" : "$") + Math.abs(v).toLocaleString("en-US", { maximumFractionDigits: 0 });
    const fmtPct = (v) => v.toFixed(2) + "%";

    function populateSelect(id, values) {
      const sel = document.getElementById(id);
      values.sort().forEach((val) => {
        const opt = document.createElement("option");
        opt.value = val;
        opt.textContent = val;
        sel.appendChild(opt);
      });
    }

    populateSelect("fRegion", [...new Set(RAW_DATA.map((d) => d.r))]);
    populateSelect("fCategory", [...new Set(RAW_DATA.map((d) => d.c))]);
    populateSelect("fSegment", [...new Set(RAW_DATA.map((d) => d.seg))]);
    populateSelect("fShip", [...new Set(RAW_DATA.map((d) => d.sm))]);

    function getFiltered() {
      const sd = document.getElementById("fStartDate").value || "2023-01-01";
      const ed = document.getElementById("fEndDate").value || "2024-11-30";
      const r = document.getElementById("fRegion").value;
      const c = document.getElementById("fCategory").value;
      const seg = document.getElementById("fSegment").value;
      const sm = document.getElementById("fShip").value;
      return RAW_DATA.filter((d) =>
        d.dt >= sd &&
        d.dt <= ed &&
        (r === "ALL" || d.r === r) &&
        (c === "ALL" || d.c === c) &&
        (seg === "ALL" || d.seg === seg) &&
        (sm === "ALL" || d.sm === sm)
      );
    }

    function renderDashboard() {
      const rows = getFiltered();
      document.getElementById("recordBadge").textContent = `${rows.length.toLocaleString()} Orders Filtered`;

      const totalSales = rows.reduce((a, b) => a + b.s, 0);
      const totalProfit = rows.reduce((a, b) => a + b.p, 0);
      const totalUnits = rows.reduce((a, b) => a + b.q, 0);
      const uniqueCustomers = new Set(rows.map((d) => d.cid)).size;
      const avgDisc = rows.length ? (rows.reduce((a, b) => a + b.d, 0) / rows.length) * 100 : 0;
      const lossCount = rows.filter((d) => d.p < 0).length;
      const margin = totalSales ? (totalProfit / totalSales) * 100 : 0;
      const aov = rows.length ? totalSales / rows.length : 0;
      const lossRate = rows.length ? (lossCount / rows.length) * 100 : 0;

      document.getElementById("kpiSales").textContent = fmtCurrency(totalSales);
      document.getElementById("kpiUnits").textContent = `${totalUnits.toLocaleString()} units sold`;
      document.getElementById("kpiProfit").textContent = fmtCurrency(totalProfit);
      document.getElementById("kpiAov").textContent = `Avg Order: ${fmtCurrency(aov)}`;
      document.getElementById("kpiMargin").textContent = fmtPct(margin);
      document.getElementById("kpiDisc").textContent = `Avg Discount: ${fmtPct(avgDisc)}`;
      document.getElementById("kpiCustomers").textContent = uniqueCustomers.toLocaleString();
      document.getElementById("kpiOrders").textContent = rows.length.toLocaleString();
      document.getElementById("kpiLossRate").textContent = fmtPct(lossRate);
      document.getElementById("kpiLossCount").textContent = `${lossCount.toLocaleString()} loss-making orders`;

      // 1. Line Chart (Monthly Sales & Profit)
      const monthMap = {};
      rows.forEach((d) => {
        if (!monthMap[d.ym]) monthMap[d.ym] = { s: 0, p: 0 };
        monthMap[d.ym].s += d.s;
        monthMap[d.ym].p += d.p;
      });
      const months = Object.keys(monthMap).sort();
      Plotly.newPlot("lineChart", [
        { x: months, y: months.map((m) => monthMap[m].s), name: "Sales ($)", type: "scatter", mode: "lines+markers", line: { color: "#1d4ed8", width: 2.5 }, fill: "tozeroy", fillcolor: "rgba(29,78,216,0.08)" },
        { x: months, y: months.map((m) => monthMap[m].p), name: "Profit ($)", type: "scatter", mode: "lines+markers", line: { color: "#10b981", width: 2.5 } }
      ], { margin: { t: 15, b: 55, l: 60, r: 15 }, xaxis: { tickangle: -40 }, legend: { orientation: "h", y: 1.12 } }, { responsive: true });

      // 2. Donut Chart (Category Breakdown)
      const catMap = {};
      rows.forEach((d) => { catMap[d.c] = (catMap[d.c] || 0) + d.s; });
      const catKeys = Object.keys(catMap);
      Plotly.newPlot("donutChart", [{
        labels: catKeys,
        values: catKeys.map((k) => catMap[k]),
        type: "pie",
        hole: 0.48,
        marker: { colors: ["#2563eb", "#10b981", "#f59e0b"] },
        textinfo: "label+percent"
      }], { margin: { t: 15, b: 15, l: 15, r: 15 }, showlegend: true }, { responsive: true });

      // 3. Bar Chart (Sub-Category)
      const subMap = {};
      rows.forEach((d) => {
        if (!subMap[d.sc]) subMap[d.sc] = { s: 0, p: 0 };
        subMap[d.sc].s += d.s;
        subMap[d.sc].p += d.p;
      });
      const subs = Object.keys(subMap).sort((a, b) => subMap[b].s - subMap[a].s);
      Plotly.newPlot("barChart", [
        { x: subs, y: subs.map((k) => subMap[k].s), name: "Sales ($)", type: "bar", marker: { color: "#3b82f6" } },
        { x: subs, y: subs.map((k) => subMap[k].p), name: "Profit ($)", type: "bar", marker: { color: subs.map((k) => subMap[k].p >= 0 ? "#10b981" : "#ef4444") } }
      ], { barmode: "group", margin: { t: 15, b: 85, l: 60, r: 15 }, xaxis: { tickangle: -35 }, legend: { orientation: "h", y: 1.12 } }, { responsive: true });

      // 4. US Map (State)
      const stMap = {};
      rows.forEach((d) => {
        if (!stMap[d.st]) stMap[d.st] = { sn: d.sn, s: 0, p: 0 };
        stMap[d.st].s += d.s;
        stMap[d.st].p += d.p;
      });
      const stCodes = Object.keys(stMap);
      Plotly.newPlot("mapChart", [{
        type: "choropleth",
        locationmode: "USA-states",
        locations: stCodes,
        z: stCodes.map((c) => stMap[c].p),
        text: stCodes.map((c) => `${stMap[c].sn}<br>Sales: ${fmtCurrency(stMap[c].s)}<br>Profit: ${fmtCurrency(stMap[c].p)}`),
        hoverinfo: "text",
        colorscale: "Viridis",
        colorbar: { title: "Profit ($)" }
      }], { geo: { scope: "usa", bgcolor: "rgba(0,0,0,0)" }, margin: { t: 10, b: 10, l: 10, r: 10 } }, { responsive: true });

      // 5. Top 10 Products by Sales
      const prodMap = {};
      rows.forEach((d) => {
        if (!prodMap[d.pn]) prodMap[d.pn] = { s: 0, p: 0 };
        prodMap[d.pn].s += d.s;
        prodMap[d.pn].p += d.p;
      });
      const topProds = Object.keys(prodMap).sort((a, b) => prodMap[b].s - prodMap[a].s).slice(0, 10).reverse();
      Plotly.newPlot("topProductsChart", [{
        y: topProds,
        x: topProds.map((k) => prodMap[k].s),
        text: topProds.map((k) => `${fmtCurrency(prodMap[k].s)} (Profit: ${fmtCurrency(prodMap[k].p)})`),
        hoverinfo: "y+text",
        type: "bar",
        orientation: "h",
        marker: { color: "#2563eb" }
      }], { margin: { t: 15, b: 40, l: 155, r: 20 }, xaxis: { title: "Total Sales ($)" } }, { responsive: true });

      // 6. Top 10 Customers by Spend
      const custMap = {};
      rows.forEach((d) => {
        if (!custMap[d.cn]) custMap[d.cn] = { s: 0, p: 0, n: 0 };
        custMap[d.cn].s += d.s;
        custMap[d.cn].p += d.p;
        custMap[d.cn].n += 1;
      });
      const topCusts = Object.keys(custMap).sort((a, b) => custMap[b].s - custMap[a].s).slice(0, 10).reverse();
      Plotly.newPlot("topCustomersChart", [{
        y: topCusts,
        x: topCusts.map((k) => custMap[k].s),
        text: topCusts.map((k) => `${fmtCurrency(custMap[k].s)} | ${custMap[k].n} orders | Profit: ${fmtCurrency(custMap[k].p)}`),
        hoverinfo: "y+text",
        type: "bar",
        orientation: "h",
        marker: { color: "#0d9488" }
      }], { margin: { t: 15, b: 40, l: 110, r: 20 }, xaxis: { title: "Total Spend ($)" } }, { responsive: true });

      // 7. Matrix Table (Category > Sub-Category x Year)
      const mat = {};
      rows.forEach((d) => {
        if (!mat[d.c]) mat[d.c] = {};
        if (!mat[d.c][d.sc]) mat[d.c][d.sc] = { n: 0, q: 0, s23: 0, s24: 0, s: 0, p: 0, dsum: 0 };
        const m = mat[d.c][d.sc];
        m.n += 1; m.q += d.q; m.s += d.s; m.p += d.p; m.dsum += d.d;
        if (d.y === 2023) m.s23 += d.s;
        if (d.y === 2024) m.s24 += d.s;
      });

      const tbody = document.querySelector("#matrixTable tbody");
      tbody.innerHTML = "";
      Object.keys(mat).sort().forEach((cat) => {
        const cAgg = { n: 0, q: 0, s23: 0, s24: 0, s: 0, p: 0, dsum: 0 };
        Object.keys(mat[cat]).sort().forEach((sc) => {
          const m = mat[cat][sc];
          cAgg.n += m.n; cAgg.q += m.q; cAgg.s23 += m.s23; cAgg.s24 += m.s24; cAgg.s += m.s; cAgg.p += m.p; cAgg.dsum += m.dsum;
          const mPct = m.s ? (m.p / m.s) * 100 : 0;
          const dPct = m.n ? (m.dsum / m.n) * 100 : 0;
          tbody.innerHTML += `<tr>
            <td>${cat}</td><td>${sc}</td><td>${m.n.toLocaleString()}</td><td>${m.q.toLocaleString()}</td>
            <td>${fmtCurrency(m.s23)}</td><td>${fmtCurrency(m.s24)}</td><td>${fmtCurrency(m.s)}</td>
            <td class="${m.p >= 0 ? 'pos' : 'neg'}">${fmtCurrency(m.p)}</td>
            <td class="${mPct >= 0 ? 'pos' : 'neg'}">${fmtPct(mPct)}</td>
            <td>${fmtPct(dPct)}</td>
          </tr>`;
        });
        const cMPct = cAgg.s ? (cAgg.p / cAgg.s) * 100 : 0;
        const cDPct = cAgg.n ? (cAgg.dsum / cAgg.n) * 100 : 0;
        tbody.innerHTML += `<tr class="cat-total">
          <td>${cat} Total</td><td>All Sub-Categories</td><td>${cAgg.n.toLocaleString()}</td><td>${cAgg.q.toLocaleString()}</td>
          <td>${fmtCurrency(cAgg.s23)}</td><td>${fmtCurrency(cAgg.s24)}</td><td>${fmtCurrency(cAgg.s)}</td>
          <td class="${cAgg.p >= 0 ? 'pos' : 'neg'}">${fmtCurrency(cAgg.p)}</td>
          <td class="${cMPct >= 0 ? 'pos' : 'neg'}">${fmtPct(cMPct)}</td>
          <td>${fmtPct(cDPct)}</td>
        </tr>`;
      });
    }

    ["fStartDate", "fEndDate", "fRegion", "fCategory", "fSegment", "fShip"].forEach((id) => {
      document.getElementById(id).addEventListener("change", renderDashboard);
    });
    document.getElementById("resetBtn").addEventListener("click", () => {
      document.getElementById("fStartDate").value = "2023-01-01";
      document.getElementById("fEndDate").value = "2024-11-30";
      ["fRegion", "fCategory", "fSegment", "fShip"].forEach((id) => {
        document.getElementById(id).value = "ALL";
      });
      renderDashboard();
    });

    renderDashboard();
  </script>
</body>
</html>
"""


def build_dashboard() -> None:
    df = pd.read_csv(DATA_CSV)
    compact = [
        {
            "y": int(r["order_year"]),
            "dt": str(r["order_date"])[:10],
            "ym": str(r["order_year_month"]),
            "r": str(r["region"]),
            "st": str(r["state_code"]),
            "sn": str(r["state"]),
            "c": str(r["category"]),
            "sc": str(r["sub_category"]),
            "pn": str(r["product_name"]),
            "cid": str(r["customer_id"]),
            "cn": str(r["customer_name"]),
            "seg": str(r["segment"]),
            "sm": str(r["ship_mode"]),
            "s": round(float(r["sales"]), 2),
            "p": round(float(r["profit"]), 2),
            "q": int(r["quantity"]),
            "d": round(float(r["discount"]), 2),
        }
        for _, r in df.iterrows()
    ]
    OUT_HTML.parent.mkdir(parents=True, exist_ok=True)
    html = HTML_TEMPLATE.replace("__DATA_JSON__", json.dumps(compact, separators=(",", ":")))
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"[+] Interactive Executive BI Dashboard saved: {OUT_HTML} ({len(html)/1024:.1f} KB)")


if __name__ == "__main__":
    build_dashboard()
