# Task 2: SQL Data Extraction & Business Insights Report

**Organization:** ApexPlanet  
**Database:** `task-2/data/superstore_analytics.db` (SQLite + SQLAlchemy)  
**Dataset Scope:** 5,000 sales orders, 700 customers, 3,006 products, 12 states across 4 US regions (2023-01 to 2024-11).

---

## Executive Highlights from SQL Queries

1. **Top Revenue Product (Q1):** `Furnishings Pro Model 9` (Furniture) generated **$13,211.79** in sales with **$1,433.52** profit.
2. **Discount Threshold Discovery (Q5):** Orders with **0% (No Discount)** achieved a **24.92%** average margin and **0.00%** loss rate, whereas **> 30% (Heavy Discount)** yielded **-57.97%** average margin and **100.00%** loss-making orders.
3. **Leading Region (Q6):** **East** led total revenue at **$1,656,936.62** (26.47% share) and **$146,105.54** net profit.
4. **Most Profitable State (Q10):** **North Carolina** (South) ranked #1 with **$68,226.10** net profit and a **12.54%** margin.

---

## Business Question SQL Outputs

### Q1: Top 5 Products by Sales Revenue

| product_id | product_name | category | sub_category | order_count | units_sold | total_sales | total_profit | profit_margin_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| FUR-FUR-100209 | Furnishings Pro Model 9 | Furniture | Furnishings | 8 | 50 | 13,211.79 | 1,433.52 | 10.85 |
| TEC-ACC-100138 | Accessories Pro Model 38 | Technology | Accessories | 5 | 33 | 10,595.34 | 3,107.01 | 29.32 |
| TEC-MAC-100251 | Machines Pro Model 1 | Technology | Machines | 4 | 26 | 10,522.38 | 691.35 | 6.57 |
| OFF-PAP-100127 | Paper Pro Model 27 | Office Supplies | Paper | 4 | 31 | 10,465.67 | 2,616.42 | 25.00 |
| TEC-MAC-100095 | Machines Pro Model 45 | Technology | Machines | 6 | 35 | 10,372.06 | 146.85 | 1.42 |

### Q2: Monthly Sales Trend & MoM Growth (%)

| order_year_month | total_orders | total_units | total_sales | total_profit | profit_margin_pct | prev_month_sales | mom_sales_growth_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2023-01 | 254 | 1326 | 351,798.61 | 27,894.67 | 7.93 | — | — |
| 2023-02 | 177 | 889 | 238,678.45 | 22,178.87 | 9.29 | 351,798.61 | -32.15 |
| 2023-03 | 237 | 1203 | 310,191.36 | 30,709.34 | 9.90 | 238,678.45 | 29.96 |
| 2023-04 | 196 | 1010 | 248,543.75 | 21,048.90 | 8.47 | 310,191.36 | -19.87 |
| 2023-05 | 205 | 1070 | 276,339.55 | 23,378.30 | 8.46 | 248,543.75 | 11.18 |
| 2023-06 | 219 | 1115 | 269,201.92 | 17,252.73 | 6.41 | 276,339.55 | -2.58 |
| 2023-07 | 233 | 1124 | 293,164.66 | 26,399.06 | 9.00 | 269,201.92 | 8.90 |
| 2023-08 | 245 | 1260 | 315,054.68 | 22,250.06 | 7.06 | 293,164.66 | 7.47 |
| 2023-09 | 226 | 1129 | 297,039.38 | 12,951.13 | 4.36 | 315,054.68 | -5.72 |
| 2023-10 | 195 | 982 | 245,099.70 | 22,210.39 | 9.06 | 297,039.38 | -17.49 |
| 2023-11 | 229 | 1043 | 258,825.16 | 16,549.66 | 6.39 | 245,099.70 | 5.60 |
| 2023-12 | 236 | 1104 | 257,773.91 | 17,470.57 | 6.78 | 258,825.16 | -0.41 |
| 2024-01 | 245 | 1277 | 313,089.32 | 34,911.22 | 11.15 | 257,773.91 | 21.46 |
| 2024-02 | 183 | 907 | 212,877.58 | 22,701.50 | 10.66 | 313,089.32 | -32.01 |
| 2024-03 | 212 | 1015 | 263,585.60 | 15,419.61 | 5.85 | 212,877.58 | 23.82 |
| 2024-04 | 209 | 1059 | 241,790.61 | 18,944.95 | 7.84 | 263,585.60 | -8.27 |
| 2024-05 | 220 | 1147 | 301,801.57 | 34,962.59 | 11.58 | 241,790.61 | 24.82 |
| 2024-06 | 209 | 1030 | 250,369.60 | 23,872.20 | 9.53 | 301,801.57 | -17.04 |
| 2024-07 | 227 | 1065 | 260,984.11 | 21,471.90 | 8.23 | 250,369.60 | 4.24 |
| 2024-08 | 205 | 1077 | 263,620.71 | 28,786.17 | 10.92 | 260,984.11 | 1.01 |
| 2024-09 | 206 | 1041 | 262,819.66 | 24,425.08 | 9.29 | 263,620.71 | -0.30 |
| 2024-10 | 216 | 1073 | 249,059.80 | 23,426.72 | 9.41 | 262,819.66 | -5.24 |
| 2024-11 | 216 | 1114 | 277,092.73 | 23,389.12 | 8.44 | 249,059.80 | 11.26 |

### Q3: Customer Segmentation by Spend Tier

| spend_tier | customer_count | avg_orders_per_customer | tier_total_sales | tier_total_profit | revenue_share_pct |
| --- | --- | --- | --- | --- | --- |
| Gold ($9k - $12k) | 229 | 7.15 | 2,392,804.64 | 201,994.87 | 38.23 |
| Silver ($6k - $9k) | 255 | 7.11 | 1,924,216.13 | 153,169.37 | 30.74 |
| Platinum ($12k+) | 96 | 7.24 | 1,352,181.43 | 127,368.83 | 21.60 |
| Bronze (< $6k) | 120 | 7.12 | 589,600.22 | 50,071.67 | 9.42 |

### Q4: Category & Sub-Category Profitability

| category | sub_category | total_orders | total_units | total_sales | total_profit | profit_margin_pct | profitability_rank |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Technology | Accessories | 433 | 2263 | 556,774.38 | 107,792.43 | 19.36 | 1 |
| Technology | Phones | 398 | 2032 | 498,825.02 | 91,273.92 | 18.30 | 2 |
| Technology | Copiers | 429 | 2066 | 530,301.40 | 91,131.42 | 17.18 | 3 |
| Technology | Machines | 411 | 2108 | 520,111.51 | 83,287.18 | 16.01 | 4 |
| Office Supplies | Paper | 256 | 1306 | 328,906.33 | 31,008.32 | 9.43 | 5 |
| Office Supplies | Art | 239 | 1232 | 315,228.28 | 30,983.26 | 9.83 | 6 |
| Office Supplies | Storage | 234 | 1111 | 268,755.90 | 27,590.56 | 10.27 | 7 |
| Office Supplies | Labels | 213 | 1064 | 275,480.18 | 25,058.30 | 9.10 | 8 |
| Office Supplies | Binders | 228 | 1192 | 310,489.59 | 24,526.13 | 7.90 | 9 |
| Office Supplies | Envelopes | 263 | 1346 | 325,461.18 | 22,872.79 | 7.03 | 10 |
| Office Supplies | Appliances | 236 | 1162 | 272,882.07 | 21,459.27 | 7.86 | 11 |
| Furniture | Chairs | 399 | 1948 | 493,564.35 | 4,517.70 | 0.92 | 12 |
| Furniture | Bookcases | 438 | 2170 | 543,315.95 | -1,549.36 | -0.29 | 13 |
| Furniture | Tables | 408 | 2000 | 496,323.90 | -8,372.75 | -1.69 | 14 |
| Furniture | Furnishings | 415 | 2060 | 522,382.38 | -18,974.43 | -3.63 | 15 |

### Q5: Discount Bracket Impact on Profitability

| discount_bracket | order_count | total_sales | total_profit | avg_profit_per_order | avg_margin_pct | loss_making_orders | loss_order_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 0% (No Discount) | 2516 | 3,195,913.04 | 797,596.89 | 317.01 | 24.92 | 0 | 0.00 |
| 1% - 10% | 1013 | 1,226,889.80 | 122,105.80 | 120.54 | 9.91 | 0 | 0.00 |
| 11% - 20% | 743 | 934,731.03 | -40,508.51 | -54.52 | -4.65 | 483 | 65.01 |
| 21% - 30% | 379 | 469,187.13 | -95,630.13 | -252.32 | -19.89 | 379 | 100.00 |
| > 30% (Heavy Discount) | 349 | 432,081.42 | -250,959.31 | -719.08 | -57.97 | 349 | 100.00 |

### Q6: Regional Revenue Share & Profit Ranking

| region | total_orders | unique_customers | total_sales | total_profit | profit_margin_pct | revenue_share_pct | profit_rank |
| --- | --- | --- | --- | --- | --- | --- | --- |
| East | 1288 | 615 | 1,656,936.62 | 146,105.54 | 8.82 | 26.47 | 1 |
| Central | 1257 | 607 | 1,638,230.02 | 107,676.31 | 6.57 | 26.17 | 4 |
| South | 1251 | 619 | 1,576,123.71 | 145,295.86 | 9.22 | 25.18 | 2 |
| West | 1204 | 609 | 1,387,512.07 | 133,527.03 | 9.62 | 22.17 | 3 |

### Q7: Shipping Mode Efficiency & Margins

| ship_mode | total_orders | avg_shipping_days | min_shipping_days | max_shipping_days | total_sales | total_profit | profit_margin_pct |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Same Day | 1307 | 3.13 | 1 | 6 | 1,639,561.78 | 141,278.47 | 8.62 |
| Second Class | 1260 | 3.20 | 1 | 6 | 1,576,370.39 | 141,198.55 | 8.96 |
| First Class | 1238 | 3.26 | 1 | 6 | 1,568,445.02 | 120,396.14 | 7.68 |
| Standard Class | 1195 | 3.25 | 1 | 6 | 1,474,425.23 | 129,731.58 | 8.80 |

### Q8: #1 Highest-Spending Customer per Region

| region | customer_id | customer_name | orders_in_region | region_sales | region_profit |
| --- | --- | --- | --- | --- | --- |
| Central | CG-10290 | Customer 290 | 4 | 13,236.69 | 2,346.85 |
| East | CG-10394 | Customer 394 | 5 | 11,150.72 | -999.34 |
| West | CG-10324 | Customer 324 | 3 | 10,280.36 | 220.95 |
| South | CG-10230 | Customer 230 | 4 | 9,281.89 | 1,501.18 |

### Q9: Quarterly Performance & QoQ Sales Change

| order_year | order_quarter | total_orders | total_sales | total_profit | profit_margin_pct | qoq_sales_change |
| --- | --- | --- | --- | --- | --- | --- |
| 2023 | 2023Q1 | 668 | 900,668.42 | 80,782.88 | 8.97 | — |
| 2023 | 2023Q2 | 620 | 794,085.22 | 61,679.93 | 7.77 | -106,583.20 |
| 2023 | 2023Q3 | 704 | 905,258.72 | 61,600.25 | 6.80 | 111,173.50 |
| 2023 | 2023Q4 | 660 | 761,698.77 | 56,230.62 | 7.38 | -143,559.95 |
| 2024 | 2024Q1 | 640 | 789,552.50 | 73,032.33 | 9.25 | 27,853.73 |
| 2024 | 2024Q2 | 638 | 793,961.78 | 77,779.74 | 9.80 | 4,409.28 |
| 2024 | 2024Q3 | 638 | 787,424.48 | 74,683.15 | 9.48 | -6,537.30 |
| 2024 | 2024Q4 | 432 | 526,152.53 | 46,815.84 | 8.90 | -261,271.95 |

### Q10: State Profitability Ranking

| state | region | total_orders | total_sales | total_profit | avg_discount_pct | profit_margin_pct | profit_rank |
| --- | --- | --- | --- | --- | --- | --- | --- |
| North Carolina | South | 418 | 544,066.55 | 68,226.10 | 8.73 | 12.54 | 1 |
| Pennsylvania | East | 401 | 507,551.26 | 50,605.58 | 11.22 | 9.97 | 2 |
| New York | East | 460 | 635,330.76 | 50,477.64 | 11.41 | 7.95 | 3 |
| Oregon | West | 379 | 421,247.80 | 46,182.18 | 10.26 | 10.96 | 4 |
| Washington | West | 418 | 481,002.44 | 45,060.05 | 10.24 | 9.37 | 5 |
| Ohio | East | 427 | 514,054.60 | 45,022.32 | 12.11 | 8.76 | 6 |
| Virginia | South | 436 | 559,304.51 | 43,486.26 | 11.90 | 7.78 | 7 |
| California | West | 407 | 485,261.83 | 42,284.80 | 11.94 | 8.71 | 8 |
| Illinois | Central | 409 | 552,607.84 | 39,229.93 | 10.73 | 7.10 | 9 |
| Michigan | Central | 403 | 533,015.26 | 34,619.90 | 11.29 | 6.50 | 10 |
| Texas | Central | 445 | 552,606.92 | 33,826.48 | 11.98 | 6.12 | 11 |
| Florida | South | 397 | 472,752.65 | 33,583.50 | 11.76 | 7.10 | 12 |
