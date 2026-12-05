from multiprocessing import connection

from src.db_connection import create_connection
import os

def main()-> None:
    connection = create_connection(
    db=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT")
   )

    if connection is None:
        print("Failed to connect to the database.")
        return

    cursor = None

    try:
        cursor = connection.cursor()

        create_table_query = """
        CREATE TABLE IF NOT EXISTS retail_transactions (
            InvoiceNo VARCHAR(20),
            StockCode VARCHAR(20),
            Description TEXT,
            Quantity INT,
            InvoiceDate TIMESTAMP,
            UnitPrice DECIMAL(10, 2),
            CustomerID VARCHAR(20),
            Country VARCHAR(50)
            Revenue NUMERIC(12, 2)
        );
        """
        connection.commit()

        print("Table 'retail_transactions' created successfully.")

    except Exception as e:
        print(f"Error creating table: {e}")
        connection.rollback()
    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()

if __name__ == "__main__":
    main()            