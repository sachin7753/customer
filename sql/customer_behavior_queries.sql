-- Customer Shopping Behavior Analysis SQL Queries
-- Database: PostgreSQL / MySQL / SQLite compatible

-- 1. Revenue & Average Order Value (AOV) by Gender and Category
SELECT 
    Gender,
    Category,
    COUNT(`Customer ID`) AS Total_Orders,
    SUM(`Purchase Amount (USD)`) AS Total_Revenue,
    ROUND(AVG(`Purchase Amount (USD)`), 2) AS Average_Order_Value
FROM customer_shopping_data
GROUP BY Gender, Category
ORDER BY Total_Revenue DESC;

-- 2. Customer Subscription Rate and Spending Comparison
SELECT 
    `Subscription Status`,
    COUNT(`Customer ID`) AS Customer_Count,
    ROUND(AVG(`Purchase Amount (USD)`), 2) AS Avg_Purchase_Amount,
    ROUND(AVG(`Previous Purchases`), 2) AS Avg_Previous_Purchases,
    SUM(`Purchase Amount (USD)`) AS Total_Revenue
FROM customer_shopping_data
GROUP BY `Subscription Status`;

-- 3. Top Performing Product Categories by Season
SELECT 
    Season,
    Category,
    COUNT(`Customer ID`) AS Units_Sold,
    SUM(`Purchase Amount (USD)`) AS Total_Sales
FROM customer_shopping_data
GROUP BY Season, Category
ORDER BY Season, Total_Sales DESC;

-- 4. Impact of Discounts & Promo Codes on Subscription & Loyalty
SELECT 
    `Discount Applied`,
    `Subscription Status`,
    COUNT(`Customer ID`) AS Customer_Count,
    ROUND(AVG(`Purchase Amount (USD)`), 2) AS Avg_Spend,
    ROUND(AVG(`Review Rating`), 2) AS Avg_Rating
FROM customer_shopping_data
GROUP BY `Discount Applied`, `Subscription Status`
ORDER BY Customer_Count DESC;

-- 5. Customer Purchasing Frequency vs Lifetime Orders (Loyalty)
SELECT 
    `Frequency of Purchases`,
    COUNT(`Customer ID`) AS Total_Customers,
    ROUND(AVG(`Previous Purchases`), 1) AS Avg_Lifetime_Purchases,
    ROUND(AVG(`Purchase Amount (USD)`), 2) AS Avg_Order_Value
FROM customer_shopping_data
GROUP BY `Frequency of Purchases`
ORDER BY Avg_Lifetime_Purchases DESC;

-- 6. Revenue Breakdown by Payment Method
SELECT 
    `Payment Method`,
    COUNT(`Customer ID`) AS Transactions,
    SUM(`Purchase Amount (USD)`) AS Total_Revenue,
    ROUND(100.0 * COUNT(`Customer ID`) / (SELECT COUNT(*) FROM customer_shopping_data), 2) AS Transaction_Share_Pct
FROM customer_shopping_data
GROUP BY `Payment Method`
ORDER BY Total_Revenue DESC;
