-- Overall Retail Transaction Summary
SELECT COUNT(*) AS total_records,
COUNT(DISTINCT InvoiceNo) AS total_invoices,
COUNT(DISTINCT CustomerID) AS total_customers,
SUM(Revenue) AS total_revenue
FROM retail_transactions

-- Monthly Revenue Trend
SELECT
EXTRACT(YEAR FROM InvoiceDate) AS year,
EXTRACT(MONTH FROM InvoiceDate) AS month,
SUM(Revenue) AS monthly_revenue 
FROM retail_transactions
GROUP BY year,month
ORDER BY year,month;

-- Top 10 Products by Revenue
SELECT 
StockCode,
Description,
SUM(Quantity) AS total_quantity_sold,
SUM(Revenue) AS total_revenue
FROM retail_transactions
GROUP BY StockCode , Description
ORDER BY total_revenue DESC
LIMIT 10;

-- Top 10 Customers by Revenue
SELECT 
CustomerID,
COUNT(DISTINCT InvoiceNo) AS total_orders,
SUM(Revenue) AS total_revenue
FROM retail_transactions
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY total_revenue DESC
LIMIT 10;

-- Top 10 Countries by Revenue
SELECT 
Country,
COUNT(DISTINCT InvoiceNo) AS total_orders,
SUM(Revenue) AS total_revenue
FROM retail_transactions
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 10;

-- Average Order Value
SELECT 
COUNT(DISTINCT InvoiceNo) AS total_orders,
SUM(Revenue) AS total_revenue,
ROUND((SUM(Revenue))/(COUNT(DISTINCT InvoiceNo)),2) AS average_order_value
FROM retail_transactions

-- Cancelled Order Details
SELECT 
InvoiceNo,
COUNT(*) AS total_items,
SUM(Quantity) AS total_quantity,
SUM(Revenue) AS total_revenue
FROM retail_transactions
WHERE InvoiceNo LIKE 'C%'
GROUP BY InvoiceNo
ORDER BY InvoiceNo;

-- Top 10 Returned Products by Quantity
SELECT 
Description,
ABS(SUM(Quantity)) AS total_returned_quantity
FROM retail_transactions
WHERE Quantity<0
GROUP BY StockCode, Description
ORDER BY total_returned_quantity DESC
LIMIT 10;


-- Monthly Sales and Order Performance
SELECT 
EXTRACT(YEAR FROM InvoiceDate) AS sales_year,
EXTRACT(MONTH FROM InvoiceDate) AS sales_month,
TO_CHAR(InvoiceDate,'Month') AS month_name,
ROUND(SUM(Revenue),2) AS monthly_revenue,
COUNT(DISTINCT InvoiceNo) AS total_orders
FROM retail_transactions
WHERE InvoiceNo NOT LIKE 'C%'
GROUP BY EXTRACT(YEAR FROM InvoiceDate),
EXTRACT(MONTH FROM InvoiceDate),
TO_CHAR(InvoiceDate,'Month')
ORDER BY sales_year, sales_month

-- Top 10 Customers by Order Count
SELECT CustomerID,
COUNT(DISTINCT InvoiceNo) AS total_orders,
SUM(Revenue) AS total_revenue
FROM retail_transactions
WHERE CustomerID IS NOT NULL
AND InvoiceNo NOT LIKE 'C%'
GROUP BY CustomerID 
ORDER BY total_orders DESC
LIMIT 10;

-- Customer Revenue Segmentation
SELECT CustomerID,
ROUND(SUM(Revenue),2) AS total_revenue,
CASE WHEN SUM(Revenue)>5000 THEN
'High Value'
WHEN SUM(Revenue)>=1000 THEN
'Medium Value'
ELSE 'Low Value'
END AS customer_segment
FROM retail_transactions
WHERE CustomerID IS NOT NULL
AND InvoiceNo NOT LIKE 'C%'
GROUP BY CustomerID 
ORDER BY total_revenue DESC;

-- Customer Count and Revenue by Segment
SELECT Customer_segment,
COUNT(*) AS total_customers,
ROUND(SUM(total_revenue),2) AS segment_revenue
FROM(
SELECT CustomerID,
SUM(Revenue) AS total_revenue,
CASE WHEN SUM(Revenue)>5000 THEN
'High Value'
WHEN SUM(Revenue)>=1000 THEN
'Medium Value'
ELSE 'Low Value'
END AS customer_segment
FROM retail_transactions
WHERE CustomerID IS NOT NULL
AND InvoiceNo NOT LIKE 'C%'
GROUP BY CustomerID 
) AS cutomer_data
GROUP BY customer_segment
ORDER BY segment_revenue DESC;

-- Repeat Customer Order and Revenue Summary
SELECT CustomerID,
COUNT(DISTINCT InvoiceNo) AS total_orders,
ROUND(SUM(Revenue),2) AS total_revenue
FROM retail_transactions
WHERE CustomerID IS NOT NULL
AND InvoiceNo NOT LIKE 'C%'
GROUP BY CustomerID 
HAVING COUNT(DISTINCT InvoiceNo)>1
ORDER BY total_orders DESC;

-- Daily Sales Performance
SELECT 
DATE(InvoiceDate) AS sales_date,
ROUND(SUM(Revenue),2) AS daily_revenue,
COUNT(DISTINCT InvoiceNo) AS total_orders,
SUM(Quantity) AS total_quantity_sold
FROM retail_transactions
WHERE InvoiceNo NOT LIKE 'C%'
GROUP BY DATE(InvoiceDate)
ORDER BY sales_date;

-- Sales Performance by Day of Week
SELECT 
TO_CHAR(InvoiceDate,'Day') AS day_name,
EXTRACT(ISODOW FROM InvoiceDate) AS day_number,
ROUND(SUM(REVENUE),2)AS total_revenue,
COUNT(DISTINCT InvoiceNo) AS total_orders
FROM retail_transactions
WHERE InvoiceNo NOT LIKE 'C%'
GROUP BY 
TO_CHAR(InvoiceDate,'Day'),
EXTRACT(ISODOW FROM InvoiceDate)
ORDER BY day_number;

-- Best and Worst Performing Products
SELECT 
StockCode,
Description,
SUM(Quantity) AS total_quantity_sold,
ROUND(SUM(Revenue),2) AS total_revenue
FROM retail_transactions
WHERE InvoiceNo NOT LIKE 'C%'
GROUP BY StockCode, Description
ORDER BY total_revenue DESC;

--Duplicate Record Detection
SELECT
InvoiceNo,
StockCode,
COUNT(*) AS duplicate_count
FROM retail_transactions
GROUP BY InvoiceNo, StockCode
HAVING COUNT(*) > 1
ORDER BY duplicate_count DESC;

--NULL Value Analysis
SELECT
COUNT(*) FILTER (WHERE InvoiceNo IS NULL) AS null_invoice_no,
COUNT(*) FILTER (WHERE StockCode IS NULL) AS null_stock_code,
COUNT(*) FILTER (WHERE Description IS NULL) AS null_description,
COUNT(*) FILTER (WHERE Quantity IS NULL) AS null_quantity,
COUNT(*) FILTER (WHERE InvoiceDate IS NULL) AS null_invoice_date,
COUNT(*) FILTER (WHERE UnitPrice IS NULL) AS null_unit_price,
COUNT(*) FILTER (WHERE CustomerID IS NULL) AS null_customer_id,
COUNT(*) FILTER (WHERE Country IS NULL) AS null_country,
COUNT(*) FILTER (WHERE Revenue IS NULL) AS null_revenue
FROM retail_transactions;

--Invalid Data Analysis
SELECT 
COUNT(*) FILTER (WHERE Quantity = 0) AS zero_quantity_records,
COUNT(*) FILTER (WHERE UnitPrice < 0) AS negative_price_records,
COUNT(*) FILTER (WHERE UnitPrice = 0) AS zero_price_records,
COUNT(*) FILTER (WHERE Quantity < 0) AS nagative_quantity_records,
COUNT(*) FILTER (WHERE Revenue < 0) AS negative_revenue_records
FROM retail_transactions;

--SQL Indexing and Query Optimisation
CREATE INDEX idx_retail_customer_id
ON retail_transactions(CustomerID);

--
SELECT
*
FROM pg_indexes
WHERE tablename='retail_transactions';

