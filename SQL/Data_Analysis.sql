USE demand_forecasting;

-- 1. Calculate the total quantity of products sold across all stores
SELECT
    SUM(Quantity) AS Total_Units_Sold
FROM sales;


-- 2. Count the total number of sales records
SELECT
    COUNT(*) AS Total_Sales_Records
FROM sales;


-- 3. Calculate the average daily sales across all stores and products
SELECT
    ROUND(AVG(Daily_Sales), 2) AS Average_Daily_Sales
FROM (
    SELECT
        Sale_Date,
        SUM(Quantity) AS Daily_Sales
    FROM sales
    GROUP BY Sale_Date
) AS daily_sales;


-- 4. Analyse monthly sales trends to identify changes in demand
SELECT
    YEAR(Sale_Date) AS Year,
    MONTH(Sale_Date) AS Month,
    SUM(Quantity) AS Total_Units_Sold
FROM sales
GROUP BY
    YEAR(Sale_Date),
    MONTH(Sale_Date)
ORDER BY
    Year,
    Month;


-- 5. Analyse weekly sales trends to identify weekly demand patterns
SELECT
    YEAR(Sale_Date) AS Year,
    WEEK(Sale_Date, 3) AS Week_Number,
    SUM(Quantity) AS Total_Units_Sold
FROM sales
GROUP BY
    YEAR(Sale_Date),
    WEEK(Sale_Date, 3)
ORDER BY
    Year,
    Week_Number;


-- 6. Calculate total units sold for each product
SELECT
    p.Product_ID,
    p.Product_Name,
    SUM(s.Quantity) AS Total_Units_Sold
FROM sales s
JOIN products p
    ON s.Product_ID = p.Product_ID
GROUP BY
    p.Product_ID,
    p.Product_Name
ORDER BY Total_Units_Sold DESC;


-- 7. Identify the top 10 best-selling products
SELECT
    p.Product_ID,
    p.Product_Name,
    SUM(s.Quantity) AS Total_Units_Sold
FROM sales s
JOIN products p
    ON s.Product_ID = p.Product_ID
GROUP BY
    p.Product_ID,
    p.Product_Name
ORDER BY Total_Units_Sold DESC
LIMIT 10;


-- 8. Identify the bottom 10 slow-moving products
SELECT
    p.Product_ID,
    p.Product_Name,
    COALESCE(SUM(s.Quantity), 0) AS Total_Units_Sold
FROM products p
LEFT JOIN sales s
    ON p.Product_ID = s.Product_ID
GROUP BY
    p.Product_ID,
    p.Product_Name
ORDER BY Total_Units_Sold ASC
LIMIT 10;


-- 9. Calculate total units sold by each store
SELECT
    st.Store_ID,
    st.Store_Name,
    SUM(s.Quantity) AS Total_Units_Sold
FROM sales s
JOIN stores st
    ON s.Store_ID = st.Store_ID
GROUP BY
    st.Store_ID,
    st.Store_Name
ORDER BY Total_Units_Sold DESC;


-- 10. Calculate average daily sales for each store
SELECT
    Store_ID,
    ROUND(AVG(Daily_Sales), 2) AS Average_Daily_Sales
FROM (
    SELECT
        Store_ID,
        Sale_Date,
        SUM(Quantity) AS Daily_Sales
    FROM sales
    GROUP BY Store_ID, Sale_Date
) AS store_daily_sales
GROUP BY Store_ID
ORDER BY Average_Daily_Sales DESC;
