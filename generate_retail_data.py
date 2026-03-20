import pandas as pd
import numpy as np
import datetime
import random

def generate_retail_sales(file_output="retail_sales.csv", n_rows=105000):
    np.random.seed(123)
    random.seed(123)
    
    # Store dimensions
    store_ids = [f"ST_{str(i).zfill(3)}" for i in range(1, 51)]
    regions = ['North', 'South', 'East', 'West']
    store_region_map = {s: random.choice(regions) for s in store_ids}
    
    # Product dimensions
    categories = ['Electronics', 'Clothing', 'Home & Kitchen', 'Beauty', 'Sports']
    subcats = {
        'Electronics': ['Phones', 'Laptops', 'Accessories', 'Audio'],
        'Clothing': ['Men', 'Women', 'Kids', 'Footwear'],
        'Home & Kitchen': ['Appliances', 'Decor', 'Cookware', 'Furniture'],
        'Beauty': ['Skincare', 'Makeup', 'Haircare', 'Fragrance'],
        'Sports': ['Fitness Equipment', 'Outdoor', 'Apparel', 'Accessories']
    }
    
    product_ids = [f"PRD_{str(i).zfill(4)}" for i in range(1, 1001)]
    prod_cat_map = {p: random.choice(categories) for p in product_ids}
    prod_subcat_map = {p: random.choice(subcats[prod_cat_map[p]]) for p in product_ids}
    
    # Customer dimensions
    customer_ids = [f"CUST_{str(i).zfill(5)}" for i in range(1, 20000)]
    customer_segments = ['Regular', 'Premium', 'Occasional', 'New']
    cust_segment_map = {c: np.random.choice(customer_segments, p=[0.5, 0.15, 0.25, 0.1]) for c in customer_ids}
    
    # Date logic
    start_date = datetime.date(2023, 1, 1)
    end_date = datetime.date(2024, 12, 31)
    date_range = [start_date + datetime.timedelta(days=x) for x in range((end_date-start_date).days + 1)]
    
    # Generate transactions
    dates = random.choices(date_range, k=n_rows)
    # Add seasonal weight: higher in Nov/Dec
    for i in range(len(dates)):
        if random.random() < 0.3 and dates[i].month not in [11, 12]:
            dates[i] = random.choice([d for d in date_range if d.month in [11, 12]])
            
    chosen_prods = random.choices(product_ids, k=n_rows)
    chosen_custs = random.choices(customer_ids, k=n_rows)
    chosen_stores = random.choices(store_ids, k=n_rows)
    
    # Calculate price based on category
    base_price = []
    for p in chosen_prods:
        cat = prod_cat_map[p]
        if cat == 'Electronics': base_price.append(random.uniform(50, 1500))
        elif cat == 'Furniture': base_price.append(random.uniform(100, 800))
        elif cat == 'Clothing': base_price.append(random.uniform(10, 150))
        else: base_price.append(random.uniform(5, 100))
        
    quantities = np.clip(np.random.negative_binomial(1, 0.3, n_rows), 1, 25)
    
    df = pd.DataFrame({
        'TransactionID': [f"TXN_{str(i).zfill(7)}" for i in range(1, n_rows+1)],
        'Date': dates,
        'CustomerID': chosen_custs,
        'CustomerSegment': [cust_segment_map[c] for c in chosen_custs],
        'StoreID': chosen_stores,
        'Region': [store_region_map[s] for s in chosen_stores],
        'ProductID': chosen_prods,
        'Category': [prod_cat_map[p] for p in chosen_prods],
        'SubCategory': [prod_subcat_map[p] for p in chosen_prods],
        'Quantity': quantities,
        'UnitPrice': np.round(base_price, 2)
    })
    
    df['TotalAmount'] = np.round(df['Quantity'] * df['UnitPrice'], 2)
    df['DiscountApplied'] = np.random.choice([0, 0.05, 0.1, 0.15, 0.2], n_rows, p=[0.6, 0.15, 0.1, 0.1, 0.05])
    df['FinalTotal'] = np.round(df['TotalAmount'] * (1 - df['DiscountApplied']), 2)
    
    # Identify missing values (resume says 15% missing data via imputation)
    # Inject 15% missing data into Region, CustomerSegment, DiscountApplied
    mask = np.random.rand(n_rows)
    df.loc[mask < 0.05, 'Region'] = np.nan
    df.loc[(mask >= 0.05) & (mask < 0.10), 'CustomerSegment'] = np.nan
    df.loc[(mask >= 0.10) & (mask < 0.15), 'DiscountApplied'] = np.nan
    
    # Inject outliers (detected via IQR in resume)
    outlier_idx = np.random.choice(df.index, size=int(n_rows*0.01), replace=False)
    df.loc[outlier_idx, 'Quantity'] = np.random.randint(50, 500, size=len(outlier_idx))
    df.loc[outlier_idx, 'FinalTotal'] = df.loc[outlier_idx, 'Quantity'] * df.loc[outlier_idx, 'UnitPrice']
    
    df.to_csv(file_output, index=False)
    print(f"Generated {file_output} with {n_rows} rows.")

if __name__ == '__main__':
    generate_retail_sales()
