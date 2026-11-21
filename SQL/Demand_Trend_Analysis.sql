USE demand_forecasting;

-- Compare product demand between 2013 and 2017

SELECT
    Product_ID,
    SUM(CASE WHEN YEAR(Sale_Date) = 2013
        THEN Quantity ELSE 0 END) AS Sales_2013,
    SUM(CASE WHEN YEAR(Sale_Date) = 2017
        THEN Quantity ELSE 0 END) AS Sales_2017,
    ROUND(
        (
            SUM(CASE WHEN YEAR(Sale_Date) = 2017
                THEN Quantity ELSE 0 END) -
            SUM(CASE WHEN YEAR(Sale_Date) = 2013
                THEN Quantity ELSE 0 END)
        ) * 100.0 /
        NULLIF(
            SUM(CASE WHEN YEAR(Sale_Date) = 2013
                THEN Quantity ELSE 0 END), 0
        ), 2
    ) AS Demand_Change_Percentage,
    CASE
        WHEN SUM(CASE WHEN YEAR(Sale_Date) = 2017
            THEN Quantity ELSE 0 END) >
             SUM(CASE WHEN YEAR(Sale_Date) = 2013
            THEN Quantity ELSE 0 END)
        THEN 'Increasing'
        WHEN SUM(CASE WHEN YEAR(Sale_Date) = 2017
            THEN Quantity ELSE 0 END) <
             SUM(CASE WHEN YEAR(Sale_Date) = 2013
            THEN Quantity ELSE 0 END)
        THEN 'Decreasing'
        ELSE 'Stable'
    END AS Demand_Trend
FROM sales
GROUP BY Product_ID
ORDER BY Demand_Change_Percentage DESC;


-- Analyse average monthly demand for each product

SELECT
    Product_ID,
    Month_Number,
    MONTHNAME(
        CONCAT('2000-', LPAD(Month_Number, 2, '0'), '-01')
    ) AS Month_Name,
    ROUND(AVG(Monthly_Sales), 2) AS Average_Monthly_Sales
FROM (
    SELECT
        Product_ID,
        YEAR(Sale_Date) AS Year,
        MONTH(Sale_Date) AS Month_Number,
        SUM(Quantity) AS Monthly_Sales
    FROM sales
    GROUP BY
        Product_ID,
        YEAR(Sale_Date),
        MONTH(Sale_Date)
) AS monthly_sales
GROUP BY
    Product_ID,
    Month_Number
ORDER BY
    Product_ID,
    Month_Number;

-- Identify products with inconsistent monthly demand

SELECT
    Product_ID,
    ROUND(AVG(Monthly_Sales), 2) AS Average_Monthly_Sales,
    ROUND(STDDEV(Monthly_Sales), 2) AS Demand_Std_Deviation,
    ROUND(
        STDDEV(Monthly_Sales) / NULLIF(AVG(Monthly_Sales), 0) * 100,
        2
    ) AS Demand_Variability_Percentage
FROM (
    SELECT
        Product_ID,
        YEAR(Sale_Date) AS Year,
        MONTH(Sale_Date) AS Month,
        SUM(Quantity) AS Monthly_Sales
    FROM sales
    GROUP BY
        Product_ID,
        YEAR(Sale_Date),
        MONTH(Sale_Date)
) AS monthly_sales
GROUP BY Product_ID
ORDER BY Demand_Variability_Percentage DESC;

-- Identify products with unusually high daily demand

WITH daily_product_sales AS (
    SELECT
        Product_ID,
        Sale_Date,
        SUM(Quantity) AS Daily_Sales
    FROM sales
    GROUP BY Product_ID, Sale_Date
),

product_statistics AS (
    SELECT
        Product_ID,
        AVG(Daily_Sales) AS Average_Daily_Sales,
        STDDEV(Daily_Sales) AS Sales_Std_Deviation
    FROM daily_product_sales
    GROUP BY Product_ID
)

SELECT
    d.Product_ID,
    d.Sale_Date,
    d.Daily_Sales,
    ROUND(p.Average_Daily_Sales, 2) AS Average_Daily_Sales,
    ROUND(p.Sales_Std_Deviation, 2) AS Sales_Std_Deviation
FROM daily_product_sales d
JOIN product_statistics p
    ON d.Product_ID = p.Product_ID
WHERE d.Daily_Sales >
      p.Average_Daily_Sales + (2 * p.Sales_Std_Deviation)
ORDER BY d.Daily_Sales DESC;

