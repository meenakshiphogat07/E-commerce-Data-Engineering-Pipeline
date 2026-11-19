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