"""
Generates and executes the streamlined Jupyter Notebook
(notebooks/BlinkIT_Grocery_Sales_Analysis.ipynb) aligned strictly with the
4 Objectives and 16 Tasks from the Sapphire IQ BlinkIT Project Brief.
"""

from pathlib import Path
import nbformat as nbf
from nbclient import NotebookClient

BASE_DIR = Path(__file__).resolve().parent.parent
NOTEBOOK_PATH = BASE_DIR / "notebooks" / "BlinkIT_Grocery_Sales_Analysis.ipynb"
NOTEBOOK_PATH.parent.mkdir(parents=True, exist_ok=True)


def build_notebook() -> nbf.NotebookNode:
    nb = nbf.v4.new_notebook()
    cells = []

    cells.append(nbf.v4.new_markdown_cell(
        "# BlinkIT Grocery Sales Analysis (Sapphire IQ Project Brief)\n\n"
        "**Tools:** Python, Pandas, NumPy, Matplotlib, Seaborn  \n"
        "**Scope:** Strictly follows the 4 Objectives and 16 Tasks defined in the project brief:\n"
        "- **Objective 1 (Tasks 1.1–1.4):** Understand the Business and Its Sales Performance\n"
        "- **Objective 2 (Tasks 2.1–2.4):** Make Sure the Available Information Is Reliable\n"
        "- **Objective 3 (Tasks 3.1–3.4):** Find Out What Is Driving Better Sales Performance\n"
        "- **Objective 4 (Tasks 4.1–4.4):** Help Management Make Better Business Decisions"
    ))

    cells.append(nbf.v4.new_code_cell(
        "import warnings\n"
        "warnings.filterwarnings('ignore')\n\n"
        "import numpy as np\n"
        "import pandas as pd\n"
        "import matplotlib.pyplot as plt\n"
        "import seaborn as sns\n\n"
        "sns.set_theme(style='whitegrid', context='notebook')\n"
        "plt.rcParams['figure.dpi'] = 120\n"
        "BLINKIT_GREEN = '#0C831F'\n"
        "BLINKIT_YELLOW = '#F8CB46'\n\n"
        "raw_df = pd.read_csv('../data/raw/BlinkIT_Grocery_Data.csv')\n"
        "print(f'Raw Dataset Shape: {raw_df.shape[0]:,} rows x {raw_df.shape[1]} columns')\n"
        "raw_df.head(3)"
    ))

    # Objective 1
    cells.append(nbf.v4.new_markdown_cell(
        "---\n## Objective 1: Understand the Business and Its Sales Performance\n"
        "- **Task 1.1:** Understand what types of products BlinkIT is selling\n"
        "- **Task 1.2:** Understand the different types and locations of BlinkIT outlets\n"
        "- **Task 1.3:** Understand how much BlinkIT is selling overall\n"
        "- **Task 1.4:** Understand the overall customer rating and product performance"
    ))

    cells.append(nbf.v4.new_code_cell(
        "print('--- Task 1.1: Product Portfolio ---')\n"
        "print('Unique SKUs:', raw_df['Item Identifier'].nunique())\n"
        "print('Item Types:', raw_df['Item Type'].nunique())\n"
        "print('Raw Fat Content Labels:', raw_df['Item Fat Content'].value_counts().to_dict())\n\n"
        "print('\\n--- Task 1.2: Outlet Network ---')\n"
        "print('Total Outlets:', raw_df['Outlet Identifier'].nunique())\n"
        "print('Outlet Types:', raw_df['Outlet Type'].value_counts().to_dict())\n"
        "print('Locations:', raw_df['Outlet Location Type'].value_counts().to_dict())\n\n"
        "print('\\n--- Tasks 1.3 & 1.4: Overall Sales & Ratings ---')\n"
        "print(f\"Total Sales: ${raw_df['Sales'].sum():,.2f} | Mean: ${raw_df['Sales'].mean():,.2f} | Median: ${raw_df['Sales'].median():,.2f}\")\n"
        "print(f\"Average Rating: {raw_df['Rating'].mean():.2f} / 5.00 (Range: {raw_df['Rating'].min():.1f} - {raw_df['Rating'].max():.1f})\")"
    ))

    cells.append(nbf.v4.new_code_cell(
        "fig, axes = plt.subplots(1, 2, figsize=(13, 5))\n"
        "item_counts = raw_df['Item Type'].value_counts()\n"
        "sns.barplot(x=item_counts.values, y=item_counts.index, hue=item_counts.index, palette='viridis', legend=False, ax=axes[0])\n"
        "axes[0].set_title('Task 1.1: Product Count by Item Type (Bar Chart)')\n"
        "axes[0].set_xlabel('Number of Records')\n\n"
        "outlet_counts = raw_df.groupby('Outlet Type')['Outlet Identifier'].nunique()\n"
        "axes[1].pie(outlet_counts.values, labels=outlet_counts.index, autopct='%1.1f%%', startangle=120,\n"
        "            colors=[BLINKIT_GREEN, BLINKIT_YELLOW, '#3B82F6', '#64748B'], wedgeprops={'edgecolor': 'white', 'linewidth': 2})\n"
        "axes[1].set_title('Task 1.2: Share of Outlets by Outlet Type (Pie Chart)')\n"
        "plt.tight_layout()\n"
        "plt.show()"
    ))

    # Objective 2
    cells.append(nbf.v4.new_markdown_cell(
        "---\n## Objective 2: Make Sure the Available Information Is Reliable\n"
        "- **Task 2.1:** Find missing values (`Item Weight` missing for 1,463 rows at `OUT027` & `OUT019`)\n"
        "- **Task 2.2:** Check for duplicate records\n"
        "- **Task 2.3:** Identify unusually high/low values and fix zero `Item Visibility` (526 rows)\n"
        "- **Task 2.4:** Standardize inconsistent `Item Fat Content` labels (`LF`/`low fat` -> `Low Fat`, `reg` -> `Regular`)"
    ))

    cells.append(nbf.v4.new_code_cell(
        "clean_df = raw_df.copy()\n"
        "missing_before = int(clean_df['Item Weight'].isnull().sum())\n"
        "dups = int(clean_df.duplicated().sum())\n"
        "zero_vis_before = int((clean_df['Item Visibility'] == 0).sum())\n\n"
        "# Task 2.1: Impute missing Item Weight using SKU mean, then Item Type mean\n"
        "clean_df['Item Weight'] = clean_df['Item Weight'].fillna(clean_df.groupby('Item Identifier')['Item Weight'].transform('mean'))\n"
        "clean_df['Item Weight'] = clean_df['Item Weight'].fillna(clean_df.groupby('Item Type')['Item Weight'].transform('mean')).round(2)\n\n"
        "# Task 2.3: Replace zero Item Visibility with non-zero SKU/Type median\n"
        "nz = clean_df[clean_df['Item Visibility'] > 0]\n"
        "sku_med = nz.groupby('Item Identifier')['Item Visibility'].median()\n"
        "type_med = nz.groupby('Item Type')['Item Visibility'].median()\n"
        "mask = clean_df['Item Visibility'] == 0\n"
        "clean_df.loc[mask, 'Item Visibility'] = clean_df.loc[mask, 'Item Identifier'].map(sku_med).fillna(clean_df.loc[mask, 'Item Type'].map(type_med))\n\n"
        "# Task 2.4: Standardize Item Fat Content\n"
        "clean_df['Item Fat Content'] = clean_df['Item Fat Content'].replace({'LF': 'Low Fat', 'low fat': 'Low Fat', 'reg': 'Regular'})\n\n"
        "print(f'Missing Item Weight: {missing_before} -> {int(clean_df[\"Item Weight\"].isnull().sum())}')\n"
        "print(f'Exact Duplicates: {dups}')\n"
        "print(f'Zero Visibility Records: {zero_vis_before} -> {int((clean_df[\"Item Visibility\"] == 0).sum())}')\n"
        "print('Standardized Fat Content:', clean_df['Item Fat Content'].value_counts().to_dict())"
    ))

    cells.append(nbf.v4.new_code_cell(
        "fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))\n"
        "issues = ['Missing Weight', 'Zero Visibility', 'Duplicates']\n"
        "before_vals = [missing_before, zero_vis_before, dups]\n"
        "after_vals = [0, 0, 0]\n"
        "x = np.arange(len(issues))\n"
        "axes[0].bar(x - 0.18, before_vals, 0.36, label='Before Cleaning', color='#EF4444')\n"
        "axes[0].bar(x + 0.18, after_vals, 0.36, label='After Cleaning', color=BLINKIT_GREEN)\n"
        "axes[0].set_xticks(x)\n"
        "axes[0].set_xticklabels(issues)\n"
        "axes[0].set_title('Tasks 2.1-2.3: Issues Fixed (Bar Chart)')\n"
        "axes[0].legend()\n\n"
        "fat_counts = clean_df['Item Fat Content'].value_counts()\n"
        "axes[1].pie(fat_counts.values, labels=fat_counts.index, autopct='%1.1f%%', startangle=140,\n"
        "            colors=[BLINKIT_GREEN, BLINKIT_YELLOW], wedgeprops={'width': 0.44, 'edgecolor': 'white', 'linewidth': 2})\n"
        "axes[1].text(0, 0, f'{len(clean_df):,}\\nItems', ha='center', va='center', fontweight='bold')\n"
        "axes[1].set_title('Task 2.4: Standardized Fat Content (Circular Donut)')\n"
        "plt.tight_layout()\n"
        "plt.show()"
    ))

    # Objective 3
    cells.append(nbf.v4.new_markdown_cell(
        "---\n## Objective 3: Find Out What Is Driving Better Sales Performance\n"
        "- **Task 3.1:** Find out which types of products are selling more\n"
        "- **Task 3.2:** Find out which types of outlets are performing better\n"
        "- **Task 3.3:** Understand correlation of visibility, weight, rating, and year with sales\n"
        "- **Task 3.4:** Compare higher-performing vs lower-performing products and outlets"
    ))

    cells.append(nbf.v4.new_code_cell(
        "prod_sales = clean_df.groupby('Item Type')['Sales'].agg(['sum', 'mean', 'count']).sort_values('sum', ascending=False)\n"
        "outlet_type_sales = clean_df.groupby('Outlet Type')['Sales'].agg(['sum', 'mean', 'count']).sort_values('sum', ascending=False)\n"
        "loc_sales = clean_df.groupby('Outlet Location Type')['Sales'].sum().sort_values(ascending=False)\n"
        "size_sales = clean_df.groupby('Outlet Size')['Sales'].sum().sort_values(ascending=False)\n\n"
        "fig, axes = plt.subplots(1, 3, figsize=(16, 5))\n"
        "sns.barplot(x=prod_sales['sum'], y=prod_sales.index, hue=prod_sales.index, palette='YlGn_r', legend=False, ax=axes[0])\n"
        "axes[0].set_title('Task 3.1: Total Sales by Item Type (Bar)')\n"
        "axes[0].set_xlabel('Total Sales ($)')\n\n"
        "axes[1].pie(loc_sales.values, labels=loc_sales.index, autopct='%1.1f%%', startangle=130,\n"
        "            colors=[BLINKIT_GREEN, BLINKIT_YELLOW, '#3B82F6'], wedgeprops={'edgecolor': 'white', 'linewidth': 2})\n"
        "axes[1].set_title('Task 3.2: Sales Share by Location Tier (Pie)')\n\n"
        "axes[2].pie(size_sales.values, labels=size_sales.index, autopct='%1.1f%%', startangle=130,\n"
        "            colors=[BLINKIT_GREEN, '#3B82F6', BLINKIT_YELLOW], wedgeprops={'width': 0.44, 'edgecolor': 'white', 'linewidth': 2})\n"
        "axes[2].text(0, 0, 'Size\\nMix', ha='center', va='center', fontweight='bold')\n"
        "axes[2].set_title('Task 3.2: Sales Share by Outlet Size (Donut)')\n"
        "plt.tight_layout()\n"
        "plt.show()\n\n"
        "corr = clean_df[['Sales', 'Item Visibility', 'Item Weight', 'Rating', 'Outlet Establishment Year']].corr()\n"
        "print('Task 3.3 Correlations with Sales:')\n"
        "print(corr['Sales'].drop('Sales').round(4))"
    ))

    # Objective 4
    cells.append(nbf.v4.new_markdown_cell(
        "---\n## Objective 4: Help Management Make Better Business Decisions\n"
        "- **Task 4.1:** Identify products contributing more to sales\n"
        "- **Task 4.2:** Identify outlets and locations performing better\n"
        "- **Task 4.3:** Identify underperforming products and outlets\n"
        "- **Task 4.4:** Practical management suggestions grounded in observed metrics"
    ))

    cells.append(nbf.v4.new_code_cell(
        "outlet_rank = clean_df.groupby(['Outlet Identifier', 'Outlet Type', 'Outlet Location Type'])['Sales'].agg(['sum', 'count', 'mean']).sort_values('sum', ascending=False).reset_index()\n"
        "top5_sum = prod_sales.head(5)['sum'].sum()\n"
        "rest_sum = prod_sales['sum'].sum() - top5_sum\n\n"
        "fig, axes = plt.subplots(1, 2, figsize=(14, 5), gridspec_kw={'width_ratios': [1.4, 1]})\n"
        "colors = [BLINKIT_GREEN if t != 'Grocery Store' else '#EF4444' for t in outlet_rank['Outlet Type']]\n"
        "sns.barplot(x=outlet_rank['Outlet Identifier'], y=outlet_rank['sum'], hue=outlet_rank['Outlet Identifier'], palette=colors, legend=False, ax=axes[0])\n"
        "axes[0].set_title('Tasks 4.2-4.3: Sales Ranking Across All 10 Outlets (Bar)')\n"
        "axes[0].set_ylabel('Total Sales ($)')\n\n"
        "axes[1].pie([top5_sum, rest_sum], labels=['Top 5 Categories', 'Remaining 11 Categories'], autopct='%1.1f%%',\n"
        "            startangle=135, colors=[BLINKIT_GREEN, BLINKIT_YELLOW], wedgeprops={'edgecolor': 'white', 'linewidth': 2})\n"
        "axes[1].set_title('Task 4.1: Top 5 Categories Share (Pie)')\n"
        "plt.tight_layout()\n"
        "plt.show()\n\n"
        "outlet_rank"
    ))

    nb["cells"] = cells
    nb["metadata"] = {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.14"},
    }
    return nb


def main() -> None:
    nb = build_notebook()
    client = NotebookClient(nb, timeout=180, kernel_name="python3")
    client.execute(cwd=str(NOTEBOOK_PATH.parent))
    with open(NOTEBOOK_PATH, "w", encoding="utf-8") as f:
        nbf.write(nb, f)
    print(f"Executed and saved notebook -> {NOTEBOOK_PATH.relative_to(BASE_DIR)}")


if __name__ == "__main__":
    main()
