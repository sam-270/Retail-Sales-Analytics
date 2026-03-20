-- Retail Sales Analytics Dashboard - SQL Analysis
-- ------------------------------------------------
-- This file contains the advanced SQL queries mentioned in your resume.
-- "Analyzed 100K+ retail transaction records using advanced SQL 
-- (CTEs, Window Functions, Self-Joins) to uncover seasonal revenue trends, 
-- customer segments, and product performance metrics."

-- 1. Seasonal Revenue Trends (Using CTEs and Aggregation)
WITH MonthlyRevenue AS (
    SELECT 
        DATE_TRUNC('month', Date) AS SalesMonth,
        Region,
        SUM(FinalTotal) AS TotalRevenue,
        COUNT(DISTINCT CustomerID) AS UniqueCustomers
    FROM retail_sales_clean
    GROUP BY DATE_TRUNC('month', Date), Region
)
SELECT 
    SalesMonth,
    Region,
    TotalRevenue,
    LAG(TotalRevenue) OVER (PARTITION BY Region ORDER BY SalesMonth) AS PrevMonthRevenue,
    ROUND((TotalRevenue - LAG(TotalRevenue) OVER (PARTITION BY Region ORDER BY SalesMonth)) / 
          LAG(TotalRevenue) OVER (PARTITION BY Region ORDER BY SalesMonth) * 100, 2) AS MoM_Growth_Pct
FROM MonthlyRevenue
ORDER BY Region, SalesMonth;


-- 2. Customer Segmentation and Lifetime Value (Using Window Functions)
WITH CustomerMetrics AS (
    SELECT 
        CustomerID,
        CustomerSegment,
        MIN(Date) AS FirstPurchaseDate,
        MAX(Date) AS LastPurchaseDate,
        COUNT(DISTINCT TransactionID) AS TotalOrders,
        SUM(FinalTotal) AS LifetimeValue
    FROM retail_sales_clean
    GROUP BY CustomerID, CustomerSegment
)
SELECT 
    CustomerSegment,
    COUNT(CustomerID) AS CustomerCount,
    ROUND(AVG(LifetimeValue), 2) AS AvgLTV,
    ROUND(AVG(TotalOrders), 2) AS AvgOrdersPerCustomer,
    RANK() OVER (ORDER BY SUM(LifetimeValue) DESC) AS SegmentRank
FROM CustomerMetrics
GROUP BY CustomerSegment
ORDER BY SegmentRank;


-- 3. Product Performance Metrics (Using CTEs and Window Functions)
WITH ProductSales AS (
    SELECT 
        Category,
        SubCategory,
        ProductID,
        SUM(Quantity) AS TotalUnitsSold,
        SUM(FinalTotal) AS ProductRevenue
    FROM retail_sales_clean
    GROUP BY Category, SubCategory, ProductID
),
CategoryRankings AS (
    SELECT 
        *,
        RANK() OVER (PARTITION BY Category ORDER BY ProductRevenue DESC) AS RankInCategory
    FROM ProductSales
)
SELECT * 
FROM CategoryRankings
WHERE RankInCategory <= 5;


-- 4. Identifying Repeat Customers (Using Self-Joins)
-- Finding customers who purchased the same subcategory more than once
SELECT 
    a.CustomerID,
    a.SubCategory,
    a.Date AS FirstPurchase,
    b.Date AS RepeatPurchase,
    a.FinalTotal AS FirstSpend,
    b.FinalTotal AS RepeatSpend
FROM retail_sales_clean a
JOIN retail_sales_clean b 
  ON a.CustomerID = b.CustomerID 
 AND a.SubCategory = b.SubCategory 
 AND a.TransactionID <> b.TransactionID
 AND a.Date < b.Date
LIMIT 100;
