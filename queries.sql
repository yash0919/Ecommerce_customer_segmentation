-- E-commerce RFM analysis - sample queries for MySQL

-- 1) Total revenue by city
SELECT City, SUM(OrderAmount) AS TotalRevenue
FROM ecommerce_transactions
GROUP BY City
ORDER BY TotalRevenue DESC;

-- 2) Top 10 customers by revenue
SELECT CustomerID, SUM(OrderAmount) AS Revenue, COUNT(DISTINCT OrderID) AS Orders
FROM ecommerce_transactions
GROUP BY CustomerID
ORDER BY Revenue DESC
LIMIT 10;

-- 3) Monthly revenue trend
SELECT DATE_FORMAT(OrderDate, '%Y-%m') AS Month, SUM(OrderAmount) AS MonthlyRevenue
FROM ecommerce_transactions
GROUP BY Month
ORDER BY Month;

-- 4) RFM preparation (example - compute recency for customers)
-- Recency example: using a fixed snapshot date '2024-07-01'
SELECT CustomerID, DATEDIFF('2024-07-01', MAX(OrderDate)) AS Recency,
       COUNT(DISTINCT OrderID) AS Frequency,
       SUM(OrderAmount) AS Monetary
FROM ecommerce_transactions
GROUP BY CustomerID;