# BlinkIT Grocery Sales Analysis (Sapphire IQ Project)

Exploratory sales analysis, data reliability cleaning, performance driver evaluation, and practical management insights for **BlinkIT** grocery operations, built strictly around the **4 Objectives and 16 Tasks** in the [Project Brief PDF](docs/BlinkIT_Grocery_Sales_Analysis_Project_Brief.pdf).

**Tools Used:** Python · Pandas · NumPy · Matplotlib · Seaborn · Jupyter Notebook

---

## Project Objectives Coverage

| Objective | Focus Area | Tasks Covered |
| :--- | :--- | :--- |
| **Objective 1** | Understand the Business and Its Sales Performance | `1.1` Product types · `1.2` Outlet types & locations · `1.3` Overall sales · `1.4` Customer ratings & performance |
| **Objective 2** | Make Sure the Available Information Is Reliable | `2.1` Missing values · `2.2` Duplicate records · `2.3` Unusual high/low values · `2.4` Standardized labels |
| **Objective 3** | Find Out What Is Driving Better Sales Performance | `3.1` Top-selling products · `3.2` Better-performing outlets · `3.3` Visibility/weight/rating vs sales · `3.4` High vs low comparison |
| **Objective 4** | Help Management Make Better Business Decisions | `4.1` Top revenue products · `4.2` Better outlets & locations · `4.3` Improvement areas · `4.4` Practical recommendations |

Detailed breakdowns are documented in:
- [docs/OBJECTIVES_AND_TASKS_BREAKDOWN.md](docs/OBJECTIVES_AND_TASKS_BREAKDOWN.md)
- [docs/BUSINESS_INSIGHTS_AND_RECOMMENDATIONS.md](docs/BUSINESS_INSIGHTS_AND_RECOMMENDATIONS.md)

---

## Key Numbers at a Glance

- **Dataset Size:** `8,523` item-outlet records · `1,559` unique SKUs · `16` Item Types · `10` Outlets
- **Total Sales:** `$1,201,681.49` (Average item sales: `$140.99` · Median: `$143.01`)
- **Customer Rating:** `3.97 / 5.00` average (`1.0` to `5.0`)
- **Data Cleaning Applied:**
  - Fixed **`1,463` missing `Item Weight` values** (`OUT027`: `935`, `OUT019`: `528`) using SKU mean / Item Type mean -> `0` missing values.
  - Replaced **`526` zero `Item Visibility` values** using non-zero SKU / Item Type median -> `0` zero values.
  - Standardized **`Item Fat Content`** (`LF`, `low fat` -> `Low Fat` [`5,517`]; `reg` -> `Regular` [`3,006`]).
  - Confirmed **`0` duplicate rows** and exported [data/processed/BlinkIT_Grocery_Data_Cleaned.csv](data/processed/BlinkIT_Grocery_Data_Cleaned.csv) and `.xlsx`.

---

## Graphical Representations (Pie, Circular Donut & Bar Charts)

### Objective 1: Business & Sales Overview
- **Product Distribution by Item Type (Bar Chart):**
  ![Product Distribution](reports/figures/fig1_obj1_product_types_bar.png)
- **Outlet Types (Pie Chart) & Location Tiers (Bar Chart):**
  ![Outlet Overview](reports/figures/fig2_obj1_outlet_overview_pie_bar.png)
- **Overall Sales & Customer Rating Distribution (Bar Charts):**
  ![Sales and Rating Overview](reports/figures/fig3_obj1_sales_and_rating_overview.png)

### Objective 2: Data Reliability & Cleaning
- **Issues Before vs After Cleaning (Bar Chart) & Standardized Fat Content (Circular Donut Chart):**
  ![Data Quality Cleaning](reports/figures/fig4_obj2_data_quality_cleaning_bar_donut.png)

### Objective 3: Sales Performance Drivers
- **Sales by Product Type (Bar Chart) & Fat Content Share (Circular Donut Chart):**
  ![Product Sales Drivers](reports/figures/fig5_obj3_sales_by_product_bar_donut.png)
- **Sales by Location Tier (Pie Chart), Outlet Size (Circular Donut Chart) & Outlet Type (Bar Chart):**
  ![Outlet Sales Drivers](reports/figures/fig6_obj3_sales_by_outlet_pie_donut_bar.png)
- **Correlation Matrix & High vs Low Performing Segments (Bar Chart):**
  ![Drivers and Comparison](reports/figures/fig7_obj3_drivers_correlation_bar.png)

### Objective 4: Management Decision Insights
- **All 10 Outlets Ranked by Total Sales (Bar Chart) & Top 5 Categories Share (Pie Chart):**
  ![Outlet Ranking and Top Categories](reports/figures/fig8_obj4_outlet_ranking_and_top_categories_bar_pie.png)

---

## Program Execution Screenshots

### Execution Part 1 — Objectives 1 & 2
![Terminal Execution Objectives 1 and 2](reports/execution_screenshots/terminal_execution_part1_objectives_1_2.png)

### Execution Part 2 — Objectives 3 & 4
![Terminal Execution Objectives 3 and 4](reports/execution_screenshots/terminal_execution_part2_objectives_3_4.png)

---

## Summary of Insights & Recommendations (Objective 4)

1. **Top-Contributing Categories:** The top 5 item types (`Fruits and Vegetables`, `Snack Foods`, `Household`, `Frozen Foods`, `Dairy`) contribute **`$709,369.87` (`59.03%`)** of total revenue. `Low Fat` products account for **`64.60%` (`$776,319.69`)** of sales.
2. **Leading Formats & Locations:** `Supermarket Type1` generates **`65.54%` (`$787,549.89`)** of total sales, `Tier 3` locations lead at **`39.29%` (`$472,133.03`)**, and `Medium` outlets lead by size at **`42.27%` (`$507,895.74`)**.
3. **Areas for Improvement:** Grocery Stores `OUT010` (`$78,131.57`, `555` items) and `OUT019` (`$73,807.58`, `528` items) maintain the same average item price (`$140.29`) and ratings (`3.98–4.00`) as Supermarkets, but stock fewer records (`528–555` vs `926–935`). Low-volume categories (`Seafood`: `$9,077.87`, `Breakfast`: `$15,596.70`, `Starchy Foods`: `$21,880.03`) also show healthy per-item averages (`$141.79–$147.84`).
4. **Practical Actions:** Maintain core inventory in the top 5 categories, gradually expand high-demand staple assortment in `OUT010` and `OUT019`, selectively test expanded availability of `Starchy Foods` / `Breakfast` / `Seafood` in high-traffic Supermarkets, and validate non-zero visibility, `Item Weight`, and standardized fat content labels during data entry.

---

## Repository Structure

```text
Blinkit-Sales-Analysis/
├── data/
│   ├── raw/
│   │   ├── BlinkIT_Grocery_Data.csv
│   │   └── BlinkIT_Grocery_Data.xlsx
│   └── processed/
│       ├── BlinkIT_Grocery_Data_Cleaned.csv
│       └── BlinkIT_Grocery_Data_Cleaned.xlsx
├── docs/
│   ├── BlinkIT_Grocery_Sales_Analysis_Project_Brief.pdf
│   ├── OBJECTIVES_AND_TASKS_BREAKDOWN.md
│   └── BUSINESS_INSIGHTS_AND_RECOMMENDATIONS.md
├── notebooks/
│   └── BlinkIT_Grocery_Sales_Analysis.ipynb
├── reports/
│   ├── execution_log.txt
│   ├── execution_screenshots/
│   └── figures/
├── scripts/
│   ├── blinkit_analysis.py
│   └── generate_notebook.py
└── README.md
```

---

## How to Run

```bash
pip install pandas numpy matplotlib seaborn openpyxl nbformat nbclient jupyter
python scripts/blinkit_analysis.py
python scripts/generate_notebook.py
```
