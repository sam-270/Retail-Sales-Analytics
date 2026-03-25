# Retail Sales Analytics Dashboard

## Project Overview
This project provides an end-to-end data analysis of a massive retail transaction dataset (100K+ records). It demonstrates core Data Analyst skills: data cleaning, exploratory data analysis (EDA), handling missing values via imputation, advanced SQL querying (CTEs, Window Functions), and data visualization via Tableau.

## Technologies Used
- **Python:** `pandas`, `numpy` (Data Cleaning, Feature Engineering)
- **SQL (PostgreSQL/DuckDB syntax):** CTEs, Window Functions (`RANK()`, `LAG()`), Self-Joins
- **Tableau:** Interactive Dashboard & KPI Scorecards

## 1. Python Data Cleaning Pipeline (`retail_eda.py`)
The raw dataset (`retail_sales.csv`) contained intentionally injected data quality issues:
- **15% Missing Data:** 
  - `Region` was imputed using the mode based on historical `StoreID`.
  - `CustomerSegment` was imputed utilizing the median historical behavior.
  - `DiscountApplied` was filled assuming a baseline of 0.0.
- **Outlier Detection:** Used the **Interquartile Range (IQR)** method to identify and cap severe volume anomalies in the `Quantity` field.
- **Feature Engineering:** Extracted 8 new variables (Month, Quarter, IsWeekend, HolidaySeason, RevenueBin, etc.) to allow deep-dive seasonal analysis.

## 2. Advanced SQL Analysis (`retail_analysis.sql`)
The cleaned dataset (`retail_sales_clean.csv`) was queried to answer complex business questions:
1. **Seasonal Revenue Trends:** Calculated Month-over-Month (MoM) growth percentage using the `LAG()` window function.
2. **Customer Segmentation & LTV:** Computed average Lifetime Value (LTV) and ranked segments using `RANK()`.
3. **Product Performance:** Ranked top subcategories by total revenue generated.
4. **Repeat Customer Identification:** Utilized `SELF-JOINS` to track customers purchasing the same subcategory across multiple distinct transactions.

## 3. Tableau Dashboard Architecture
*https://public.tableau.com/views/SalesAnalysis_17739379312840/Dashboard1?:language=en-US&publish=yes&:sid=&:redirect=auth&:display_count=n&:origin=viz_share_link*

The interactive Tableau dashboard visualizes the clean dataset for stakeholders:
- **KPI Scorecards:** Total Revenue, Total Orders, Average Order Value (AOV), and Total Customers.
- **Trend Lines:** Month-over-Month revenue tracking across all 4 regions.
- **Bar Charts:** Top 5 selling subcategories.
- **Interactive Filters:** Allows stakeholders to filter by Category, Region, and Customer Segment.

## How to Run Locally
1. Run `python retail_eda.py` to clean the data and generate `retail_sales_clean.csv`.
2. Run `python run_sql_tests.py` to execute the analytical queries directly against the CSV file via duckdb.
3. Open `retail_sales_clean.csv` in Tableau Desktop / Public to view the dashboard interactively.
