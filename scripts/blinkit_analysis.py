"""
BlinkIT Grocery Sales Analysis (Sapphire IQ Project Brief)
----------------------------------------------------------
Executes ONLY the 4 Objectives and 16 Tasks specified in the project brief:
  - Objective 1 (1.1-1.4): Understand the Business and Its Sales Performance
  - Objective 2 (2.1-2.4): Make Sure the Available Information Is Reliable
  - Objective 3 (3.1-3.4): Find Out What Is Driving Better Sales Performance
  - Objective 4 (4.1-4.4): Help Management Make Better Business Decisions

Outputs:
  - Cleaned CSV & Excel datasets in data/processed/
  - Pie, Circular (Donut), and Bar charts in reports/figures/
  - Execution summary log in reports/execution_log.txt
  - Terminal execution screenshots in reports/execution_screenshots/
"""

import io
import os
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

# ---------------------------------------------------------------------------
# Project Paths & Visual Styling
# ---------------------------------------------------------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
RAW_CSV = BASE_DIR / "data" / "raw" / "BlinkIT_Grocery_Data.csv"
RAW_XLSX = BASE_DIR / "data" / "raw" / "BlinkIT_Grocery_Data.xlsx"
PROCESSED_CSV = BASE_DIR / "data" / "processed" / "BlinkIT_Grocery_Data_Cleaned.csv"
PROCESSED_XLSX = BASE_DIR / "data" / "processed" / "BlinkIT_Grocery_Data_Cleaned.xlsx"
FIGURES_DIR = BASE_DIR / "reports" / "figures"
SCREENSHOTS_DIR = BASE_DIR / "reports" / "execution_screenshots"
LOG_PATH = BASE_DIR / "reports" / "execution_log.txt"

FIGURES_DIR.mkdir(parents=True, exist_ok=True)
SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_CSV.parent.mkdir(parents=True, exist_ok=True)

sns.set_theme(style="whitegrid", context="notebook")
plt.rcParams["figure.dpi"] = 150
plt.rcParams["savefig.bbox"] = "tight"
plt.rcParams["axes.titleweight"] = "bold"

BLINKIT_YELLOW = "#F8CB46"
BLINKIT_GREEN = "#0C831F"
BLINKIT_DARK = "#1E293B"
BLINKIT_SLATE = "#64748B"
PALETTE_WARM = ["#0C831F", "#16A34A", "#F8CB46", "#F59E0B", "#3B82F6", "#64748B"]


def load_raw_data() -> pd.DataFrame:
    """Load raw dataset from CSV (creating CSV from Excel if missing)."""
    if not RAW_CSV.exists() and RAW_XLSX.exists():
        df_xlsx = pd.read_excel(RAW_XLSX)
        df_xlsx.to_csv(RAW_CSV, index=False)
    return pd.read_csv(RAW_CSV)


def print_header(title: str) -> None:
    line = "=" * 78
    print(f"\n{line}\n{title}\n{line}")


def draw_donut(ax, values, labels, colors, title, center_text):
    """Helper to draw a clean Circular (Donut) chart with percentages."""
    wedges, texts, autotexts = ax.pie(
        values,
        labels=labels,
        colors=colors[: len(values)],
        autopct="%1.1f%%",
        startangle=140,
        pctdistance=0.78,
        wedgeprops={"width": 0.44, "edgecolor": "white", "linewidth": 2},
    )
    for autotext in autotexts:
        autotext.set_color("white")
        autotext.set_fontweight("bold")
        autotext.set_fontsize(9)
    ax.text(0, 0, center_text, ha="center", va="center", fontsize=10, fontweight="bold", color=BLINKIT_DARK)
    ax.set_title(title, fontsize=12, pad=12)


# ---------------------------------------------------------------------------
# Objective 1: Understand the Business and Its Sales Performance
# ---------------------------------------------------------------------------
def objective_1_business_overview(df: pd.DataFrame) -> None:
    print_header("OBJECTIVE 1: UNDERSTAND THE BUSINESS AND ITS SALES PERFORMANCE")

    # Task 1.1: Understand what types of products BlinkIT is selling
    item_counts = df["Item Type"].value_counts()
    unique_skus = df["Item Identifier"].nunique()
    fat_raw = df["Item Fat Content"].value_counts()
    print("[Task 1.1] Product Portfolio:")
    print(f"  - Total Line Records : {len(df):,}")
    print(f"  - Unique SKUs        : {unique_skus:,}")
    print(f"  - Product Categories : {df['Item Type'].nunique()} Item Types")
    print("  - Top 5 Item Types by Record Count:")
    for name, cnt in item_counts.head(5).items():
        print(f"      * {name:<25s}: {cnt:,}")
    print(f"  - Raw Fat Content Labels: {dict(fat_raw)}")

    # Task 1.2: Understand different types and locations of BlinkIT outlets
    print("\n[Task 1.2] Outlet Network Overview:")
    print(f"  - Total Outlets      : {df['Outlet Identifier'].nunique()}")
    print(f"  - Outlet Types       : {dict(df['Outlet Type'].value_counts())}")
    print(f"  - Outlet Locations   : {dict(df['Outlet Location Type'].value_counts())}")
    print(f"  - Outlet Sizes       : {dict(df['Outlet Size'].value_counts())}")
    print(f"  - Establishment Years: {sorted(df['Outlet Establishment Year'].unique().tolist())}")

    # Task 1.3: Understand how much BlinkIT is selling overall
    total_sales = df["Sales"].sum()
    avg_sales = df["Sales"].mean()
    med_sales = df["Sales"].median()
    std_sales = df["Sales"].std()
    min_sales = df["Sales"].min()
    max_sales = df["Sales"].max()
    print("\n[Task 1.3] Overall Sales Performance:")
    print(f"  - Total Sales        : ${total_sales:,.2f}")
    print(f"  - Average Item Sales : ${avg_sales:,.2f}")
    print(f"  - Median Item Sales  : ${med_sales:,.2f}")
    print(f"  - Std Dev Sales      : ${std_sales:,.2f}")
    print(f"  - Min / Max Sales    : ${min_sales:,.2f} / ${max_sales:,.2f}")

    # Task 1.4: Understand overall customer rating and product performance
    avg_rating = df["Rating"].mean()
    med_rating = df["Rating"].median()
    print("\n[Task 1.4] Overall Customer Rating & Product Performance:")
    print(f"  - Average Rating     : {avg_rating:.2f} / 5.00")
    print(f"  - Median Rating      : {med_rating:.2f} / 5.00")
    print(f"  - Rating Range       : {df['Rating'].min():.1f} to {df['Rating'].max():.1f}")

    # Figure 1: Bar Chart of Product Types (Task 1.1)
    fig, ax = plt.subplots(figsize=(11, 5.5))
    order = item_counts.index
    sns.barplot(
        x=item_counts.values,
        y=order,
        hue=order,
        palette="viridis",
        legend=False,
        ax=ax,
    )
    for idx, val in enumerate(item_counts.values):
        ax.text(val + 12, idx, f"{val:,}", va="center", fontsize=9, fontweight="bold")
    ax.set_title("Objective 1 (Task 1.1): Product Distribution Across 16 Item Types", fontsize=13)
    ax.set_xlabel("Number of Product Records")
    ax.set_ylabel("Item Type")
    ax.set_xlim(0, item_counts.max() * 1.12)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig1_obj1_product_types_bar.png")
    plt.close()

    # Figure 2: Pie Chart + Bar Chart for Outlet Network (Task 1.2)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5.5))
    outlet_type_counts = df.groupby("Outlet Type")["Outlet Identifier"].nunique()
    axes[0].pie(
        outlet_type_counts.values,
        labels=outlet_type_counts.index,
        autopct="%1.1f%%",
        startangle=120,
        colors=PALETTE_WARM[: len(outlet_type_counts)],
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )
    axes[0].set_title("Share of 10 Outlets by Outlet Type (Pie Chart)", fontsize=12)

    loc_counts = df["Outlet Location Type"].value_counts().sort_index()
    sns.barplot(
        x=loc_counts.index,
        y=loc_counts.values,
        hue=loc_counts.index,
        palette=[BLINKIT_GREEN, BLINKIT_YELLOW, "#3B82F6"],
        legend=False,
        ax=axes[1],
    )
    for idx, val in enumerate(loc_counts.values):
        axes[1].text(idx, val + 50, f"{val:,}", ha="center", fontsize=10, fontweight="bold")
    axes[1].set_title("Product Records by Outlet Location Tier (Bar Chart)", fontsize=12)
    axes[1].set_xlabel("Outlet Location Type")
    axes[1].set_ylabel("Number of Records")
    axes[1].set_ylim(0, loc_counts.max() * 1.15)
    plt.suptitle("Objective 1 (Task 1.2): BlinkIT Outlet Types & Location Tiers", fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig2_obj1_outlet_overview_pie_bar.png")
    plt.close()

    # Figure 3: Overall Sales & Customer Rating Overview (Tasks 1.3 & 1.4)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    axes[0].hist(df["Sales"], bins=25, color=BLINKIT_GREEN, edgecolor="white", alpha=0.88)
    axes[0].axvline(avg_sales, color="crimson", linestyle="--", linewidth=2, label=f"Mean: ${avg_sales:.2f}")
    axes[0].axvline(med_sales, color=BLINKIT_YELLOW, linestyle="-", linewidth=2, label=f"Median: ${med_sales:.2f}")
    axes[0].set_title("Overall Item Sales Distribution (Bar Histogram)", fontsize=12)
    axes[0].set_xlabel("Sales ($)")
    axes[0].set_ylabel("Frequency")
    axes[0].legend()

    rating_bins = pd.cut(df["Rating"], bins=[0.9, 2.0, 3.0, 4.0, 5.0], labels=["1.0-2.0", "2.1-3.0", "3.1-4.0", "4.1-5.0"])
    rating_dist = rating_bins.value_counts().sort_index()
    sns.barplot(
        x=rating_dist.index.astype(str),
        y=rating_dist.values,
        hue=rating_dist.index.astype(str),
        palette=["#EF4444", "#F59E0B", BLINKIT_YELLOW, BLINKIT_GREEN],
        legend=False,
        ax=axes[1],
    )
    for idx, val in enumerate(rating_dist.values):
        axes[1].text(idx, val + 60, f"{val:,}", ha="center", fontsize=10, fontweight="bold")
    axes[1].set_title(f"Customer Rating Breakdown (Mean: {avg_rating:.2f}/5.0)", fontsize=12)
    axes[1].set_xlabel("Rating Bracket")
    axes[1].set_ylabel("Number of Records")
    axes[1].set_ylim(0, rating_dist.max() * 1.15)
    plt.suptitle("Objective 1 (Tasks 1.3 & 1.4): Overall Sales & Customer Ratings", fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig3_obj1_sales_and_rating_overview.png")
    plt.close()


# ---------------------------------------------------------------------------
# Objective 2: Make Sure the Available Information Is Reliable
# ---------------------------------------------------------------------------
def objective_2_data_quality_cleaning(df: pd.DataFrame) -> pd.DataFrame:
    print_header("OBJECTIVE 2: MAKE SURE THE AVAILABLE INFORMATION IS RELIABLE")
    clean_df = df.copy()

    # Task 2.1: Find missing information
    missing_before = clean_df.isnull().sum()
    missing_by_outlet = clean_df[clean_df["Item Weight"].isnull()]["Outlet Identifier"].value_counts()
    print("[Task 2.1] Missing Values Audit:")
    print(f"  - Columns with Missing Values Before: {dict(missing_before[missing_before > 0])}")
    print(f"  - Missing Item Weight by Outlet     : {dict(missing_by_outlet)}")

    # Impute missing Item Weight using Item Identifier mean, then Item Type mean
    sku_weight_mean = clean_df.groupby("Item Identifier")["Item Weight"].transform("mean")
    clean_df["Item Weight"] = clean_df["Item Weight"].fillna(sku_weight_mean)
    type_weight_mean = clean_df.groupby("Item Type")["Item Weight"].transform("mean")
    clean_df["Item Weight"] = clean_df["Item Weight"].fillna(type_weight_mean).round(2)
    print(f"  - Total Missing Values After Fix    : {int(clean_df.isnull().sum().sum())}")

    # Task 2.2: Find repeated/duplicate records
    exact_dups = int(clean_df.duplicated().sum())
    sku_outlet_dups = int(clean_df.duplicated(subset=["Item Identifier", "Outlet Identifier"]).sum())
    print("\n[Task 2.2] Duplicate Records Check:")
    print(f"  - Exact Row Duplicates              : {exact_dups}")
    print(f"  - Duplicate (SKU + Outlet) Pairs    : {sku_outlet_dups}")

    # Task 2.3: Find unusually high or unusually low values (anomalies / outliers)
    zero_vis_before = int((clean_df["Item Visibility"] == 0).sum())
    non_zero_vis = clean_df.loc[clean_df["Item Visibility"] > 0, :]
    sku_vis_med = non_zero_vis.groupby("Item Identifier")["Item Visibility"].median()
    type_vis_med = non_zero_vis.groupby("Item Type")["Item Visibility"].median()

    zero_mask = clean_df["Item Visibility"] == 0
    clean_df.loc[zero_mask, "Item Visibility"] = (
        clean_df.loc[zero_mask, "Item Identifier"]
        .map(sku_vis_med)
        .fillna(clean_df.loc[zero_mask, "Item Type"].map(type_vis_med))
    )

    print("\n[Task 2.3] Unusual Value & IQR Outlier Check:")
    print(f"  - Zero Item Visibility Count Before : {zero_vis_before} (replaced via SKU/Type median)")
    print(f"  - Zero Item Visibility Count After  : {int((clean_df['Item Visibility'] == 0).sum())}")
    for col in ["Sales", "Item Visibility", "Item Weight", "Rating"]:
        q1 = clean_df[col].quantile(0.25)
        q3 = clean_df[col].quantile(0.75)
        iqr = q3 - q1
        low_bound = q1 - 1.5 * iqr
        high_bound = q3 + 1.5 * iqr
        outliers = int(((clean_df[col] < low_bound) | (clean_df[col] > high_bound)).sum())
        print(f"  - {col:<16s}: IQR Bounds [{low_bound:.2f}, {high_bound:.2f}] -> Outliers: {outliers}")

    # Task 2.4: Standardize inconsistent labels
    fat_before = df["Item Fat Content"].value_counts()
    fat_map = {"LF": "Low Fat", "low fat": "Low Fat", "reg": "Regular"}
    clean_df["Item Fat Content"] = clean_df["Item Fat Content"].replace(fat_map)
    fat_after = clean_df["Item Fat Content"].value_counts()
    print("\n[Task 2.4] Standardize Categorical Labels:")
    print(f"  - Item Fat Content Before : {dict(fat_before)}")
    print(f"  - Item Fat Content After  : {dict(fat_after)}")

    # Sort and export cleaned dataset
    clean_df = clean_df.sort_values(["Outlet Identifier", "Item Type", "Item Identifier"]).reset_index(drop=True)
    clean_df.to_csv(PROCESSED_CSV, index=False)
    clean_df.to_excel(PROCESSED_XLSX, index=False)
    print(f"\n[Saved Clean Data] {PROCESSED_CSV.relative_to(BASE_DIR)} ({len(clean_df):,} rows x {clean_df.shape[1]} cols)")

    # Figure 4: Data Quality Fixes (Bar Chart) + Fat Content Standardization (Circular Donut Chart)
    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    issues = ["Missing Item Weight", "Zero Item Visibility", "Duplicate Rows"]
    before_vals = [int(missing_before["Item Weight"]), zero_vis_before, exact_dups]
    after_vals = [int(clean_df["Item Weight"].isnull().sum()), int((clean_df["Item Visibility"] == 0).sum()), 0]

    x = np.arange(len(issues))
    width = 0.36
    bars1 = axes[0].bar(x - width / 2, before_vals, width, label="Before Cleaning", color="#EF4444")
    bars2 = axes[0].bar(x + width / 2, after_vals, width, label="After Cleaning", color=BLINKIT_GREEN)
    for bar in bars1:
        axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 25, f"{int(bar.get_height()):,}", ha="center", fontweight="bold")
    for bar in bars2:
        axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 25, f"{int(bar.get_height()):,}", ha="center", fontweight="bold")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(issues)
    axes[0].set_ylabel("Record Count")
    axes[0].set_ylim(0, max(before_vals) * 1.18)
    axes[0].set_title("Data Quality Issues: Before vs After (Bar Chart)", fontsize=12)
    axes[0].legend()

    draw_donut(
        axes[1],
        fat_after.values,
        fat_after.index,
        [BLINKIT_GREEN, BLINKIT_YELLOW],
        "Standardized Fat Content Share (Circular Donut)",
        f"{len(clean_df):,}\nItems",
    )
    plt.suptitle("Objective 2 (Tasks 2.1-2.4): Data Reliability & Standardization", fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig4_obj2_data_quality_cleaning_bar_donut.png")
    plt.close()

    return clean_df


# ---------------------------------------------------------------------------
# Objective 3: Find Out What Is Driving Better Sales Performance
# ---------------------------------------------------------------------------
def objective_3_sales_drivers(df: pd.DataFrame) -> None:
    print_header("OBJECTIVE 3: FIND OUT WHAT IS DRIVING BETTER SALES PERFORMANCE")

    # Task 3.1: Which types of products are selling more
    prod_sales = (
        df.groupby("Item Type")
        .agg(Total_Sales=("Sales", "sum"), Avg_Sales=("Sales", "mean"), Items=("Item Identifier", "count"), Avg_Rating=("Rating", "mean"))
        .sort_values("Total_Sales", ascending=False)
    )
    fat_sales = df.groupby("Item Fat Content").agg(Total_Sales=("Sales", "sum"), Avg_Sales=("Sales", "mean"), Items=("Item Identifier", "count"))
    print("[Task 3.1] Sales by Product Type & Fat Content:")
    print("  - Top 5 Item Types by Total Sales:")
    for name, row in prod_sales.head(5).iterrows():
        print(f"      * {name:<25s}: ${row['Total_Sales']:>10,.2f} (Avg ${row['Avg_Sales']:.2f}, n={int(row['Items'])})")
    print("  - Sales by Item Fat Content:")
    for name, row in fat_sales.iterrows():
        share = row["Total_Sales"] / df["Sales"].sum() * 100
        print(f"      * {name:<10s}: ${row['Total_Sales']:>10,.2f} ({share:.2f}%, Avg ${row['Avg_Sales']:.2f})")

    # Task 3.2: Which types of outlets are performing better
    outlet_type_perf = df.groupby("Outlet Type").agg(Total_Sales=("Sales", "sum"), Avg_Sales=("Sales", "mean"), Items=("Item Identifier", "count")).sort_values("Total_Sales", ascending=False)
    loc_perf = df.groupby("Outlet Location Type").agg(Total_Sales=("Sales", "sum"), Avg_Sales=("Sales", "mean"), Items=("Item Identifier", "count")).sort_values("Total_Sales", ascending=False)
    size_perf = df.groupby("Outlet Size").agg(Total_Sales=("Sales", "sum"), Avg_Sales=("Sales", "mean"), Items=("Item Identifier", "count")).sort_values("Total_Sales", ascending=False)

    print("\n[Task 3.2] Sales by Outlet Type, Location & Size:")
    print("  - Outlet Type:")
    for name, row in outlet_type_perf.iterrows():
        share = row["Total_Sales"] / df["Sales"].sum() * 100
        print(f"      * {name:<20s}: ${row['Total_Sales']:>10,.2f} ({share:.2f}%, Avg ${row['Avg_Sales']:.2f}, n={int(row['Items'])})")
    print("  - Outlet Location Type:")
    for name, row in loc_perf.iterrows():
        share = row["Total_Sales"] / df["Sales"].sum() * 100
        print(f"      * {name:<20s}: ${row['Total_Sales']:>10,.2f} ({share:.2f}%, Avg ${row['Avg_Sales']:.2f}, n={int(row['Items'])})")
    print("  - Outlet Size:")
    for name, row in size_perf.iterrows():
        share = row["Total_Sales"] / df["Sales"].sum() * 100
        print(f"      * {name:<20s}: ${row['Total_Sales']:>10,.2f} ({share:.2f}%, Avg ${row['Avg_Sales']:.2f}, n={int(row['Items'])})")

    # Task 3.3: Relationship between visibility, weight, rating, outlet year & sales
    num_cols = ["Sales", "Item Visibility", "Item Weight", "Rating", "Outlet Establishment Year"]
    corr_matrix = df[num_cols].corr()
    print("\n[Task 3.3] Correlation with Sales (Pearson r):")
    for col in ["Item Visibility", "Item Weight", "Rating", "Outlet Establishment Year"]:
        print(f"  - Sales vs {col:<26s}: r = {corr_matrix.loc['Sales', col]:+.4f}")

    # Task 3.4: Compare better-performing vs lower-performing products and outlets
    top_3_types = prod_sales.head(3)
    bot_3_types = prod_sales.tail(3)
    supermarkets = df[df["Outlet Type"] != "Grocery Store"]
    groceries = df[df["Outlet Type"] == "Grocery Store"]
    print("\n[Task 3.4] High vs Low Performance Comparison:")
    print(f"  - Top 3 Item Types Avg Total Sales  : ${top_3_types['Total_Sales'].mean():,.2f} (Avg item ${top_3_types['Avg_Sales'].mean():.2f})")
    print(f"  - Bottom 3 Item Types Avg Total Sales: ${bot_3_types['Total_Sales'].mean():,.2f} (Avg item ${bot_3_types['Avg_Sales'].mean():.2f})")
    print(f"  - Supermarkets Total Sales (8 stores): ${supermarkets['Sales'].sum():,.2f} (Avg per store ${supermarkets['Sales'].sum()/8:,.2f})")
    print(f"  - Grocery Stores Total Sales (2 stores): ${groceries['Sales'].sum():,.2f} (Avg per store ${groceries['Sales'].sum()/2:,.2f})")

    # Figure 5: Bar Chart (Sales by Item Type) + Circular Donut Chart (Sales by Fat Content)
    fig, axes = plt.subplots(1, 2, figsize=(14, 6), gridspec_kw={"width_ratios": [1.5, 1]})
    sns.barplot(
        x=prod_sales["Total_Sales"],
        y=prod_sales.index,
        hue=prod_sales.index,
        palette="YlGn_r",
        legend=False,
        ax=axes[0],
    )
    for idx, val in enumerate(prod_sales["Total_Sales"]):
        axes[0].text(val + 2000, idx, f"${val:,.0f}", va="center", fontsize=8.5, fontweight="bold")
    axes[0].set_title("Total Sales by Product Type (Bar Chart)", fontsize=12)
    axes[0].set_xlabel("Total Sales ($)")
    axes[0].set_ylabel("Item Type")
    axes[0].set_xlim(0, prod_sales["Total_Sales"].max() * 1.18)

    draw_donut(
        axes[1],
        fat_sales["Total_Sales"].values,
        fat_sales.index,
        [BLINKIT_GREEN, BLINKIT_YELLOW],
        "Total Sales by Fat Content (Circular Donut)",
        f"${df['Sales'].sum()/1e6:.2f}M\nTotal Sales",
    )
    plt.suptitle("Objective 3 (Task 3.1): Product Sales Performance Drivers", fontsize=14, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig5_obj3_sales_by_product_bar_donut.png")
    plt.close()

    # Figure 6: Pie Chart (Outlet Location) + Circular Donut (Outlet Size) + Bar Chart (Outlet Type)
    fig, axes = plt.subplots(1, 3, figsize=(16, 5.2))
    axes[0].pie(
        loc_perf["Total_Sales"].values,
        labels=loc_perf.index,
        autopct="%1.1f%%",
        startangle=130,
        colors=[BLINKIT_GREEN, BLINKIT_YELLOW, "#3B82F6"],
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )
    axes[0].set_title("Sales Share by Location Tier (Pie)", fontsize=11.5)

    draw_donut(
        axes[1],
        size_perf["Total_Sales"].values,
        size_perf.index,
        [BLINKIT_GREEN, "#3B82F6", BLINKIT_YELLOW],
        "Sales Share by Outlet Size (Donut)",
        "Size\nMix",
    )

    sns.barplot(
        x=outlet_type_perf.index,
        y=outlet_type_perf["Total_Sales"],
        hue=outlet_type_perf.index,
        palette=[BLINKIT_GREEN, "#22C55E", BLINKIT_YELLOW, "#EF4444"],
        legend=False,
        ax=axes[2],
    )
    for idx, val in enumerate(outlet_type_perf["Total_Sales"]):
        axes[2].text(idx, val + 15000, f"${val/1000:.1f}K", ha="center", fontsize=9, fontweight="bold")
    axes[2].set_title("Total Sales by Outlet Type (Bar)", fontsize=11.5)
    axes[2].set_xlabel("Outlet Type")
    axes[2].set_ylabel("Total Sales ($)")
    axes[2].tick_params(axis="x", rotation=18)
    axes[2].set_ylim(0, outlet_type_perf["Total_Sales"].max() * 1.15)

    plt.suptitle("Objective 3 (Task 3.2): Outlet Sales Drivers (Location, Size & Type)", fontsize=14, fontweight="bold", y=1.03)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig6_obj3_sales_by_outlet_pie_donut_bar.png")
    plt.close()

    # Figure 7: Correlation Heatmap & High vs Low Outlet Comparison Bar Chart (Tasks 3.3 & 3.4)
    fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.2))
    sns.heatmap(corr_matrix, annot=True, fmt=".3f", cmap="YlGnBu", center=0, linewidths=0.5, ax=axes[0])
    axes[0].set_title("Numeric Feature Correlations with Sales", fontsize=12)

    comp_labels = ["Supermarket\n(Avg/Store)", "Grocery Store\n(Avg/Store)", "Top 3 Categories\n(Avg Total)", "Bottom 3 Categories\n(Avg Total)"]
    comp_vals = [
        supermarkets["Sales"].sum() / 8,
        groceries["Sales"].sum() / 2,
        top_3_types["Total_Sales"].mean(),
        bot_3_types["Total_Sales"].mean(),
    ]
    comp_colors = [BLINKIT_GREEN, "#EF4444", "#3B82F6", "#F59E0B"]
    sns.barplot(x=comp_labels, y=comp_vals, hue=comp_labels, palette=comp_colors, legend=False, ax=axes[1])
    for idx, val in enumerate(comp_vals):
        axes[1].text(idx, val + 2500, f"${val:,.0f}", ha="center", fontsize=9.5, fontweight="bold")
    axes[1].set_title("High vs Low Performing Segments (Bar Chart)", fontsize=12)
    axes[1].set_ylabel("Sales ($)")
    axes[1].set_ylim(0, max(comp_vals) * 1.16)

    plt.suptitle("Objective 3 (Tasks 3.3 & 3.4): Numeric Drivers & High vs Low Comparison", fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig7_obj3_drivers_correlation_bar.png")
    plt.close()


# ---------------------------------------------------------------------------
# Objective 4: Help Management Make Better Business Decisions
# ---------------------------------------------------------------------------
def objective_4_management_decisions(df: pd.DataFrame) -> None:
    print_header("OBJECTIVE 4: HELP MANAGEMENT MAKE BETTER BUSINESS DECISIONS")

    # Task 4.1: Products contributing more to sales
    prod_sales = df.groupby("Item Type").agg(Total_Sales=("Sales", "sum"), Avg_Sales=("Sales", "mean"), Items=("Item Identifier", "count")).sort_values("Total_Sales", ascending=False)
    top5_sales = prod_sales.head(5)["Total_Sales"].sum()
    top5_share = top5_sales / df["Sales"].sum() * 100
    top_skus = df.groupby(["Item Identifier", "Item Type"])["Sales"].sum().sort_values(ascending=False).head(5)
    print("[Task 4.1] Top Sales-Contributing Products:")
    print(f"  - Top 5 Categories Contribute: ${top5_sales:,.2f} ({top5_share:.2f}% of total sales)")
    print("  - Top 5 Individual SKUs by Total Sales:")
    for (sku, itype), val in top_skus.items():
        print(f"      * {sku} ({itype}): ${val:,.2f}")

    # Task 4.2: Outlets and locations performing better
    outlet_perf = (
        df.groupby(["Outlet Identifier", "Outlet Type", "Outlet Location Type"])
        .agg(
            Total_Sales=("Sales", "sum"),
            Avg_Sales=("Sales", "mean"),
            Avg_Rating=("Rating", "mean"),
            Items=("Item Identifier", "count"),
            Outlet_Size=("Outlet Size", lambda s: s.mode().iloc[0] if len(s.unique()) == 1 else "Mixed"),
        )
        .sort_values("Total_Sales", ascending=False)
        .reset_index()
    )
    print("\n[Task 4.2] Individual Outlet Ranking (All 10 Outlets):")
    for _, r in outlet_perf.iterrows():
        print(
            f"  - {r['Outlet Identifier']} | {r['Outlet Type']:<17s} | {r['Outlet Location Type']} | {r['Outlet_Size']:<6s} "
            f"| Sales: ${r['Total_Sales']:>10,.2f} | Items: {int(r['Items']):>3d} | Rating: {r['Avg_Rating']:.2f}"
        )

    # Task 4.3: Products, outlets, and areas where performance can be improved
    bot_3_cats = prod_sales.tail(3)
    bot_2_outlets = outlet_perf.tail(2)
    print("\n[Task 4.3] Underperforming Areas for Improvement:")
    print("  - Lowest Total-Sales Categories:")
    for name, r in bot_3_cats.iterrows():
        print(f"      * {name:<20s}: ${r['Total_Sales']:>8,.2f} (Items: {int(r['Items'])}, Avg ${r['Avg_Sales']:.2f})")
    print("  - Lowest Total-Sales Outlets (Grocery Stores):")
    for _, r in bot_2_outlets.iterrows():
        print(f"      * {r['Outlet Identifier']} ({r['Outlet Location Type']}, {r['Outlet Type']}): ${r['Total_Sales']:,.2f} ({int(r['Items'])} items)")

    # Task 4.4: Practical suggestions grounded strictly in observed data
    print("\n[Task 4.4] Practical Business Recommendations:")
    print("  1. Prioritize Core Categories: Focus inventory availability on the top 5 categories")
    print(f"     (Fruits & Vegetables, Snack Foods, Household, Frozen Foods, Dairy = {top5_share:.1f}% of sales).")
    print("  2. Support Low-Volume Grocery Stores: Evaluate assortment expansion and visibility")
    print("     at OUT010 and OUT019, which stock ~555-528 items vs ~928-935 items at Supermarkets.")
    print("  3. Fix Catalog & Weight Tracking at Source: Enforce non-zero visibility checks (526 zero")
    print("     records corrected) and weight logging at OUT027 & OUT019 (1,463 nulls imputed).")
    print("  4. Expand Tier 3 & Supermarket Type1 Playbook: Replicate top-performing Supermarket Type1")
    print("     and Tier 3/Tier 2 Medium-outlet stocking practices across under-indexed outlets.")

    # Figure 8: Individual Outlet Ranking (Bar Chart) & Top 5 vs Other Categories Share (Pie Chart)
    fig, axes = plt.subplots(1, 2, figsize=(15, 5.5), gridspec_kw={"width_ratios": [1.45, 1]})
    bar_colors = [BLINKIT_GREEN if t != "Grocery Store" else "#EF4444" for t in outlet_perf["Outlet Type"]]
    sns.barplot(
        x=outlet_perf["Outlet Identifier"],
        y=outlet_perf["Total_Sales"],
        hue=outlet_perf["Outlet Identifier"],
        palette=bar_colors,
        legend=False,
        ax=axes[0],
    )
    for idx, val in enumerate(outlet_perf["Total_Sales"]):
        axes[0].text(idx, val + 2000, f"${val/1000:.1f}K", ha="center", fontsize=8.5, fontweight="bold")
    axes[0].set_title("Total Sales by Outlet Identifier (Bar Chart)", fontsize=12)
    axes[0].set_xlabel("Outlet Identifier (Green = Supermarket, Red = Grocery Store)")
    axes[0].set_ylabel("Total Sales ($)")
    axes[0].set_ylim(0, outlet_perf["Total_Sales"].max() * 1.15)

    rest_sales = df["Sales"].sum() - top5_sales
    axes[1].pie(
        [top5_sales, rest_sales],
        labels=["Top 5 Categories", "Remaining 11 Categories"],
        autopct="%1.1f%%",
        startangle=135,
        colors=[BLINKIT_GREEN, BLINKIT_YELLOW],
        wedgeprops={"edgecolor": "white", "linewidth": 2},
    )
    axes[1].set_title("Top 5 vs Remaining Categories Sales Share (Pie Chart)", fontsize=12)

    plt.suptitle("Objective 4 (Tasks 4.1-4.3): Management Decision Insights", fontsize=14, fontweight="bold", y=1.02)
    plt.tight_layout()
    plt.savefig(FIGURES_DIR / "fig8_obj4_outlet_ranking_and_top_categories_bar_pie.png")
    plt.close()


# ---------------------------------------------------------------------------
# Terminal Execution Screenshot Renderer
# ---------------------------------------------------------------------------
def render_terminal_screenshots(log_text: str) -> None:
    """Render clean dark-theme terminal screenshots directly from the real log output."""
    lines = log_text.strip().splitlines()
    midpoint = len(lines) // 2 + 2
    chunks = [
        ("terminal_execution_part1_objectives_1_2.png", "python scripts/blinkit_analysis.py  —  Objectives 1 & 2", lines[:midpoint]),
        ("terminal_execution_part2_objectives_3_4.png", "python scripts/blinkit_analysis.py  —  Objectives 3 & 4", lines[midpoint:]),
    ]

    for filename, title, chunk_lines in chunks:
        n_lines = len(chunk_lines)
        fig_height = max(6.5, n_lines * 0.22 + 1.2)
        fig, ax = plt.subplots(figsize=(13.5, fig_height), facecolor="#0F172A")
        ax.set_facecolor("#0F172A")
        ax.axis("off")

        # Window header bar text
        ax.text(0.015, 0.985, f"● ● ●   {title}", transform=ax.transAxes, fontsize=11, fontweight="bold",
                color="#F8CB46", family="monospace", va="top", parse_math=False)

        body = "\n".join(chunk_lines)
        ax.text(0.015, 0.94, body, transform=ax.transAxes, fontsize=8.8, color="#E2E8F0",
                family="monospace", va="top", linespacing=1.35, parse_math=False)

        plt.tight_layout()
        plt.savefig(SCREENSHOTS_DIR / filename, facecolor="#0F172A", dpi=150)
        plt.close()


# ---------------------------------------------------------------------------
# Main Runner
# ---------------------------------------------------------------------------
def main() -> None:
    buffer = io.StringIO()
    original_stdout = sys.stdout

    class TeeStream:
        def write(self, data):
            original_stdout.write(data)
            buffer.write(data)

        def flush(self):
            original_stdout.flush()

    sys.stdout = TeeStream()
    try:
        print("BlinkIT Grocery Sales Analysis — Sapphire IQ Brief Execution")
        print(f"Python {sys.version.split()[0]} | Pandas {pd.__version__} | NumPy {np.__version__} | Seaborn {sns.__version__}")

        raw_df = load_raw_data()
        objective_1_business_overview(raw_df)
        clean_df = objective_2_data_quality_cleaning(raw_df)
        objective_3_sales_drivers(clean_df)
        objective_4_management_decisions(clean_df)

        print_header("EXECUTION COMPLETE — ALL 4 OBJECTIVES & CHARTS GENERATED SUCCESSFULLY")
        chart_files = sorted(p.name for p in FIGURES_DIR.glob("*.png"))
        print(f"Total Charts Generated ({len(chart_files)}):")
        for cf in chart_files:
            print(f"  - reports/figures/{cf}")
    finally:
        sys.stdout = original_stdout

    log_content = buffer.getvalue()
    LOG_PATH.write_text(log_content, encoding="utf-8")
    render_terminal_screenshots(log_content)
    print(f"\nSaved execution log -> {LOG_PATH.relative_to(BASE_DIR)}")
    print(f"Saved terminal screenshots -> {SCREENSHOTS_DIR.relative_to(BASE_DIR)}/")


if __name__ == "__main__":
    main()
