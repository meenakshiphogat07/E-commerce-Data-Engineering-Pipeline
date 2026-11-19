from db_connection import create_connection
import os

connection = create_connection(
    db=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT")
)
cursor = None

try:
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS retail_transactions (
            InvoiceNo VARCHAR(20),
            StockCode VARCHAR(20),
            Description TEXT,
            Quantity INT,
            InvoiceDate TIMESTAMP,
            UnitPrice DECIMAL(10, 2),
            CustomerID INT,
            Country VARCHAR(50),
            Revenue NUMERIC(12, 2)
        );
    """)
    connection.commit()
    print("Table 'retail_transactions' created successfully.")
except Exception as e:
    print(f"Error creating table: {e}")
finally:
    if cursor:
        cursor.close()
    connection.close()