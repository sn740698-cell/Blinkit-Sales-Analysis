# BlinkIT Grocery Sales Analysis — Objectives & Tasks Breakdown

This document maps all **4 Objectives and 16 Tasks** from the **Sapphire IQ • BlinkIT Grocery Sales Analysis Project Brief** directly to the implemented code, cleaned dataset, and graphical outputs.

---

## Objective 1: Understand the Business and Its Sales Performance

| Task | Scope from Project Brief | Observed Results | Visual Reference |
| :--- | :--- | :--- | :--- |
| **1.1** | Understand what types of products BlinkIT is selling | **8,523 records** covering **1,559 unique SKUs** across **16 `Item Type` categories** (`Fruits and Vegetables`: 1,232; `Snack Foods`: 1,200; `Household`: 910; `Frozen Foods`: 856; `Dairy`: 682) and 5 raw fat labels. | [fig1_obj1_product_types_bar.png](../reports/figures/fig1_obj1_product_types_bar.png) |
| **1.2** | Understand different types and locations of BlinkIT outlets | **10 outlets** across **4 `Outlet Type` formats** (`Supermarket Type1`, `Grocery Store`, `Supermarket Type2`, `Supermarket Type3`), **3 `Outlet Location Type` tiers** (`Tier 3`: 3,350; `Tier 2`: 2,785; `Tier 1`: 2,388), and **3 `Outlet Size` levels** (`Medium`, `Small`, `High`). | [fig2_obj1_outlet_overview_pie_bar.png](../reports/figures/fig2_obj1_outlet_overview_pie_bar.png) |
| **1.3** | Understand how much BlinkIT is selling overall | **Total Sales:** `$1,201,681.49` \| **Mean:** `$140.99` \| **Median:** `$143.01` \| **Std Dev:** `$62.28` \| **Range:** `$31.29` – `$266.89`. | [fig3_obj1_sales_and_rating_overview.png](../reports/figures/fig3_obj1_sales_and_rating_overview.png) |
| **1.4** | Understand overall customer rating and product performance | **Average Rating:** `3.97 / 5.00` \| **Median Rating:** `4.00 / 5.00` \| **Range:** `1.0` – `5.0`. | [fig3_obj1_sales_and_rating_overview.png](../reports/figures/fig3_obj1_sales_and_rating_overview.png) |

---

## Objective 2: Make Sure the Available Information Is Reliable

| Task | Scope from Project Brief | Finding & Cleaning Action Applied | Visual Reference |
| :--- | :--- | :--- | :--- |
| **2.1** | Find missing information | Identified **1,463 missing `Item Weight` values** (`OUT027`: 935, `OUT019`: 528). Imputed via matching `Item Identifier` mean, then `Item Type` mean -> **0 missing values**. | [fig4_obj2_data_quality_cleaning_bar_donut.png](../reports/figures/fig4_obj2_data_quality_cleaning_bar_donut.png) |
| **2.2** | Find repeated/duplicate records | Verified **0 exact duplicate rows** and **0 duplicate `(Item Identifier, Outlet Identifier)` pairs**. | [fig4_obj2_data_quality_cleaning_bar_donut.png](../reports/figures/fig4_obj2_data_quality_cleaning_bar_donut.png) |
| **2.3** | Find unusually high or low values | Detected **526 zero `Item Visibility` entries** (`0.00`) and replaced with non-zero SKU/Type median. Checked IQR bounds (`Sales`: 0 outliers, `Item Weight`: 0 outliers, `Item Visibility`: 142 upper-tail points, `Rating`: 1,931 outside `[3.70, 4.50]`). | [fig4_obj2_data_quality_cleaning_bar_donut.png](../reports/figures/fig4_obj2_data_quality_cleaning_bar_donut.png) |
| **2.4** | Standardize inconsistent values | Unified `Item Fat Content` (`LF` and `low fat` -> `Low Fat` [5,517]; `reg` -> `Regular` [3,006]). Exported clean CSV & Excel (`8,523 rows x 12 cols`). | [BlinkIT_Grocery_Data_Cleaned.csv](../data/processed/BlinkIT_Grocery_Data_Cleaned.csv) |

---

## Objective 3: Find Out What Is Driving Better Sales Performance

| Task | Scope from Project Brief | Key Performance Drivers Found | Visual Reference |
| :--- | :--- | :--- | :--- |
| **3.1** | Which types of products are selling more | **Top Categories:** `Fruits and Vegetables` (`$178,124.08`), `Snack Foods` (`$175,433.92`), `Household` (`$135,976.53`). **By Fat Content:** `Low Fat` = `$776,319.69` (`64.60%`), `Regular` = `$425,361.80` (`35.40%`). | [fig5_obj3_sales_by_product_bar_donut.png](../reports/figures/fig5_obj3_sales_by_product_bar_donut.png) |
| **3.2** | Which types of outlets are performing better | **`Supermarket Type1`** leads with `$787,549.89` (`65.54%`); **`Tier 3`** locations lead with `$472,133.03` (`39.29%`); **`Medium`** outlets lead by size with `$507,895.74` (`42.27%`). | [fig6_obj3_sales_by_outlet_pie_donut_bar.png](../reports/figures/fig6_obj3_sales_by_outlet_pie_donut_bar.png) |
| **3.3** | Connection of visibility, weight, rating & year with sales | Near-zero linear correlations with per-item `Sales`: `Item Weight` (`r = +0.0260`), `Rating` (`r = +0.0113`), `Outlet Establishment Year` (`r = -0.0007`), `Item Visibility` (`r = -0.0061`). Total outlet revenue is driven primarily by **assortment depth (item count)** and **outlet format**, rather than higher average price per SKU. | [fig7_obj3_drivers_correlation_bar.png](../reports/figures/fig7_obj3_drivers_correlation_bar.png) |
| **3.4** | Compare better vs lower performing segments | **8 Supermarkets:** `$1,049,742.34` total (avg `$131,217.79`/store) vs **2 Grocery Stores:** `$151,939.15` total (avg `$75,969.57`/store). **Top 3 Categories Avg:** `$163,178.18` vs **Bottom 3 Avg:** `$15,518.20`. | [fig7_obj3_drivers_correlation_bar.png](../reports/figures/fig7_obj3_drivers_correlation_bar.png) |

---

## Objective 4: Help Management Make Better Business Decisions

| Task | Scope from Project Brief | Key Decision Output | Visual Reference |
| :--- | :--- | :--- | :--- |
| **4.1** | Products contributing more to sales | **Top 5 categories** contribute **`$709,369.87` (`59.03%`)** of total sales; top SKUs include `FDU12` (`$2,371.01`), `FDT07` (`$2,306.90`), `NCQ06` (`$2,294.71`). | [fig8_obj4_outlet_ranking_and_top_categories_bar_pie.png](../reports/figures/fig8_obj4_outlet_ranking_and_top_categories_bar_pie.png) |
| **4.2** | Outlets and locations performing better | Top individual outlets: `OUT035` (`$133,103.91`), `OUT046` (`$132,113.37`), `OUT013` (`$131,809.02`), `OUT018` (`$131,477.78`). Overall **`Tier 3`** (`39.29%`) and **`Supermarket Type1`** (`65.54%`) lead total sales. | [fig8_obj4_outlet_ranking_and_top_categories_bar_pie.png](../reports/figures/fig8_obj4_outlet_ranking_and_top_categories_bar_pie.png) |
| **4.3** | Products, outlets & areas to improve | **Lowest-volume categories:** `Seafood` (`$9,077.87`, 64 items), `Breakfast` (`$15,596.70`, 110 items), `Starchy Foods` (`$21,880.03`, 148 items). **Lowest outlets:** Grocery Stores `OUT010` (`$78,131.57`, 555 items) and `OUT019` (`$73,807.58`, 528 items). | [fig8_obj4_outlet_ranking_and_top_categories_bar_pie.png](../reports/figures/fig8_obj4_outlet_ranking_and_top_categories_bar_pie.png) |
| **4.4** | Practical suggestions | See [BUSINESS_INSIGHTS_AND_RECOMMENDATIONS.md](./BUSINESS_INSIGHTS_AND_RECOMMENDATIONS.md). | — |
