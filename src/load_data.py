import pandas as pd
from pathlib import Path
from psycopg2.extras import execute_values
from db_connection import create_connection
import os
from dotenv import load_dotenv

data_path = Path("data/processed/retail_cleaned.parquet")
df = pd.read_parquet(data_path)
load_dotenv()

connection = create_connection(
    db=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT")
)
if connection:
    print("Database connection established.")
else:
    print("Failed to establish database connection.")    

df=df.astype(object).where(pd.notna(df), None)

records = df.itertuples(index=False, name=None)
print(f"Number of records to insert: {len(df)}")
print("First 5 records:")
print(list(df.head().itertuples(index=False, name=None)))    
print(f"Type of records: {type(records)}")

insert_query = """
    INSERT INTO retail_transactions (InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country, Revenue)
    VALUES %s
"""
cursor = None

try:
    cursor = connection.cursor()
    execute_values(cursor, insert_query, records, page_size=5000)
    connection.commit()
    print(f"Inserted {cursor.rowcount} records into 'retail_transactions' table.")
except Exception as e:
    connection.rollback()
    print(f"Error inserting records: {e}")
finally:
    if cursor:
        cursor.close()
    if connection:
        connection.close()
        print("Database connection closed.")