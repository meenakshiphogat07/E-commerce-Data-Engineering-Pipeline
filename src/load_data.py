import os

import pandas as pd
from pathlib import Path
from psycopg2.extras import execute_values
from src.db_connection import create_connection

PROJECT_ROOT = Path(__file__).resolve().parents[1]

def main()->None:
    data_path = Path("data/processed/retail_cleaned.parquet")
    df = pd.read_parquet(data_path)
    
    print(f"Data loaded from {data_path}. Number of records: {len(df)}")

    df=df.astype(object).where(pd.notna(df), None)  # Convert NaN to None for database insertion
    connection = create_connection(
      db=os.getenv("DB_NAME"),
      user=os.getenv("DB_USER"),
      password=os.getenv("DB_PASSWORD"),
      host=os.getenv("DB_HOST"),
      port=os.getenv("DB_PORT")
    )
    if connection is None:
        print("Failed to establish database connection.")
        return

    try:
        cursor = connection.cursor()
        records=list(df.itertuples(index=False, name=None))

        insert_query = """
           INSERT INTO retail_transactions (InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country, Revenue)
           VALUES %s
        """

        execute_values(cursor, insert_query, records, page_size=5000)

        connection.commit()
        print(f"Inserted {cursor.rowcount} records into 'retail_transactions' table.")

    except Exception as e:
        connection.rollback()
        print(f"Error inserting records: {e}")    
        raise

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
            print("Database connection closed.")

if __name__ == "__main__":
    main()