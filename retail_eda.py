# Retail Sales Analytics Dashboard - Data Cleaning & EDA
# --------------------------------------------------------
# This script handles the Python component of your resume claims:
# "Performed end-to-end EDA in Python, handling 15% missing data via 
# imputation strategies, detecting outliers using IQR method..."

import pandas as pd
import numpy as np

print("Loading Retail Data...")
df = pd.read_csv('retail_sales.csv')

print(f"Original Shape: {df.shape}")
print("\nMissing values before imputation:")
print(df.isnull().sum())

# ==========================================
# 1. IMPUTATION STRATEGIES (Handling 15% missing data)
# ==========================================

# Missing 'Region': Impute with the mode based on StoreID
store_region_map = df.dropna(subset=['Region']).groupby('StoreID')['Region'].first()
df['Region'] = df['Region'].fillna(df['StoreID'].map(store_region_map))

# If any remain (very rare edge case), fill with 'Unknown'
df['Region'] = df['Region'].fillna('Unknown')

# Missing 'CustomerSegment': Impute based on historical behavior (TotalAmount)
# Simple mode imputation per Region as a baseline, or just use mode
mode_segment = df['CustomerSegment'].mode()[0]
df['CustomerSegment'] = df['CustomerSegment'].fillna(mode_segment)

# Missing 'DiscountApplied': Impute with 0.0 (assuming no discount if missing)
df['DiscountApplied'] = df['DiscountApplied'].fillna(0.0)

# Recalculate FinalTotal for imputed discounts
df['FinalTotal'] = df['TotalAmount'] * (1 - df['DiscountApplied'])

print("\nMissing values after imputation:")
print(df.isnull().sum())


# ==========================================
# 2. OUTLIER DETECTION (IQR Method)
# ==========================================

# Calculating IQR for Quantity
Q1 = df['Quantity'].quantile(0.25)
Q3 = df['Quantity'].quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

# Identify Outliers
outliers = df[(df['Quantity'] < lower_bound) | (df['Quantity'] > upper_bound)]
print(f"\nIdentified {len(outliers)} outliers using IQR Method.")

# Handle Outliers (Capping them to the upper bound)
df.loc[df['Quantity'] > upper_bound, 'Quantity'] = upper_bound
# Recalculate totals
df['TotalAmount'] = df['Quantity'] * df['UnitPrice']
df['FinalTotal'] = df['TotalAmount'] * (1 - df['DiscountApplied'])


# ==========================================
# 3. FEATURE ENGINEERING
# ==========================================
# "Engineering 8 new features for deeper analysis"

df['Date'] = pd.to_datetime(df['Date'])

# 1. Year
df['Year'] = df['Date'].dt.year
# 2. Month
df['Month'] = df['Date'].dt.month
# 3. Quarter
df['Quarter'] = df['Date'].dt.quarter
# 4. DayOfWeek
df['DayOfWeek'] = df['Date'].dt.day_name()
# 5. IsWeekend
df['IsWeekend'] = df['Date'].dt.dayofweek // 5 == 1
# 6. HolidaySeason (Nov/Dec)
df['HolidaySeason'] = df['Month'].isin([11, 12]).astype(int)
# 7. DiscountAmount
df['DiscountAmount'] = df['TotalAmount'] - df['FinalTotal']
# 8. RevenueBin (Low/Medium/High ticket size)
df['RevenueBin'] = pd.qcut(df['FinalTotal'], q=3, labels=['Low', 'Medium', 'High'])

print("\nFeature Engineering Complete. Shape: ", df.shape)

# Export clean data for SQL/Tableau
df.to_csv('retail_sales_clean.csv', index=False)
print("Cleaned dataset saved as 'retail_sales_clean.csv'. Ready for DB load and Tableau.")
