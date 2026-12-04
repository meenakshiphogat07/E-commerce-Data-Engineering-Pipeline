SELECT COUNT(*) AS total_records,
COUNT(DISTINCT InvoiceNo) AS total_invoices,
COUNT(DISTINCT CustomerID) AS total_customers,
SUM(Revenue) AS total_revenue
FROM retail_transactions

SELECT
EXTRACT(YEAR FROM InvoiceDate) AS year,
EXTRACT(MONTH FROM InvoiceDate) AS month,
SUM(Revenue) AS monthly_revenue 
FROM retail_transactions
GROUP BY year,month
ORDER BY year,month;

SELECT 
StockCode,
Description,
SUM(Quantity) AS total_quantity_sold,
SUM(Revenue) AS total_revenue
FROM retail_transactions
GROUP BY StockCode , Description
ORDER BY total_revenue DESC
LIMIT 10;

SELECT 
CustomerID,
COUNT(DISTINCT InvoiceNo) AS total_orders,
SUM(Revenue) AS total_revenue
FROM retail_transactions
WHERE CustomerID IS NOT NULL
GROUP BY CustomerID
ORDER BY total_revenue DESC
LIMIT 10;

SELECT 
Country,
COUNT(DISTINCT InvoiceNo) AS total_orders,
SUM(Revenue) AS total_revenue
FROM retail_transactions
GROUP BY Country
ORDER BY total_revenue DESC
LIMIT 10;

SELECT 
COUNT(DISTINCT InvoiceNo) AS total_orders,
SUM(Revenue) AS total_revenue,
ROUND((SUM(Revenue))/(COUNT(DISTINCT InvoiceNo)),2) AS average_order_value
FROM retail_transactions