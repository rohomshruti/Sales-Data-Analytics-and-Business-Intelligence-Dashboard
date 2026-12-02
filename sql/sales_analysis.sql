USE sales_analytics;

-- 1. Total Sales
SELECT SUM(Sales) AS Total_Sales
FROM superstore;

-- 2. Total Profit
SELECT SUM(Profit) AS Total_Profit
FROM superstore;

-- 3. Total Orders
SELECT COUNT(DISTINCT `Order ID`) AS Total_Orders
FROM superstore;

-- 4. Total Customers
SELECT COUNT(DISTINCT `Customer ID`) AS Total_Customers
FROM superstore;

-- 5. Total Quantity Sold
SELECT SUM(Quantity) AS Total_Quantity
FROM superstore;

-- 6. Average Discount
SELECT ROUND(AVG(Discount) * 100, 2) AS Average_Discount_Percentage
FROM superstore;

-- 7. Calculate total sales and total profit for each product category

SELECT
    Category,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Category
ORDER BY Total_Sales DESC;

-- 8. Calculate total sales and total profit for each region

SELECT
    Region,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Region
ORDER BY Total_Sales DESC;

-- 9. Identify the top 10 products based on total sales

SELECT
    `Product Name`,
    SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY `Product Name`
ORDER BY Total_Sales DESC
LIMIT 10;

-- 10. Identify the top 10 customers based on total sales

SELECT
    `Customer Name`,
    SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY `Customer Name`
ORDER BY Total_Sales DESC
LIMIT 10;

-- 11. Analyze monthly sales trends over time

SELECT
    YEAR(`Order Date`) AS Order_Year,
    MONTH(`Order Date`) AS Order_Month,
    MONTHNAME(`Order Date`) AS Month_Name,
    SUM(Sales) AS Total_Sales
FROM superstore
GROUP BY
    YEAR(`Order Date`),
    MONTH(`Order Date`),
    MONTHNAME(`Order Date`)
ORDER BY
    Order_Year,
    Order_Month;
    
-- 12. Identify the 10 products generating the highest losses

SELECT
    `Product Name`,
    SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY `Product Name`
HAVING SUM(Profit) < 0
ORDER BY Total_Profit ASC
LIMIT 10;

-- 13. Analyze sales and profit across different customer segments

SELECT
    Segment,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit,
    COUNT(DISTINCT `Customer ID`) AS Total_Customers
FROM superstore
GROUP BY Segment
ORDER BY Total_Sales DESC;

-- 14. Analyze total sales and profit for each shipping mode

SELECT
    `Ship Mode`,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY `Ship Mode`
ORDER BY Total_Sales DESC;

-- 15. Analyze the impact of discount levels on sales and profit

SELECT
    Discount,
    COUNT(*) AS Total_Records,
    SUM(Sales) AS Total_Sales,
    SUM(Profit) AS Total_Profit
FROM superstore
GROUP BY Discount
ORDER BY Discount;

-- 16. Calculate the average order value

SELECT
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(
        SUM(Sales) / COUNT(DISTINCT `Order ID`),
        2
    ) AS Average_Order_Value
FROM superstore;

-- 17. Calculate average profit earned per order

SELECT
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    ROUND(SUM(Profit), 2) AS Total_Profit,
    ROUND(
        SUM(Profit) / COUNT(DISTINCT `Order ID`),
        2
    ) AS Average_Profit_Per_Order
FROM superstore;

-- 18. Analyze yearly sales, profit, and order performance

SELECT
    YEAR(`Order Date`) AS Order_Year,
    COUNT(DISTINCT `Order ID`) AS Total_Orders,
    ROUND(SUM(Sales), 2) AS Total_Sales,
    ROUND(SUM(Profit), 2) AS Total_Profit
FROM superstore
GROUP BY YEAR(`Order Date`)
ORDER BY Order_Year;