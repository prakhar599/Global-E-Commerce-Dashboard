-- 1. Total Revenue by Region
SELECT Region, SUM(Sales) AS Total_Revenue
FROM Orders
GROUP BY Region
ORDER BY Total_Revenue DESC;

-- 2. Top 10 Products by Profit
SELECT Product_ID, Product_Name, SUM(Profit) AS Total_Profit
FROM Orders
GROUP BY Product_ID, Product_Name
ORDER BY Total_Profit DESC
LIMIT 10;

-- 3. Average Shipping Days by Region
SELECT Region, ROUND(AVG(Shipping_Days), 2) AS Avg_Shipping_Days
FROM Orders
GROUP BY Region;

-- 4. Profit Margin by Category
SELECT Category, ROUND(SUM(Profit)/SUM(Sales)*100,2) AS Profit_Margin
FROM Orders
GROUP BY Category;

-- 5. Monthly Revenue Trend
SELECT strftime('%Y-%m', Order_Date) AS Month,
       SUM(Sales) AS Monthly_Sales
FROM Orders
GROUP BY Month
ORDER BY Month;

