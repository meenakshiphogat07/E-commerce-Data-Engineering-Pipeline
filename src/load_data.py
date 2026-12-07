import os
from pathlib import Path

import pandas as pd
from psycopg2.extras import execute_values

from src.db_connection import create_connection
from src.logger_config import get_logger

logger = get_logger(__name__)
PROJECT_ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    connection = None
    cursor = None

    try:
        data_path = PROJECT_ROOT / "data" / "processed" / "retail_cleaned.parquet"
        df = pd.read_parquet(data_path)
        logger.info("Data loaded from %s: %s records.", data_path, len(df))

        # Convert NaN values to None for database insertion.
        df = df.astype(object).where(pd.notna(df), None)
        connection = create_connection(
            db=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
        )
        if connection is None:
            logger.error("Failed to establish database connection; data was not loaded.")
            return

        cursor = connection.cursor()
        records = list(df.itertuples(index=False, name=None))
        insert_query = """
            INSERT INTO retail_transactions
                (InvoiceNo, StockCode, Description, Quantity, InvoiceDate,
                 UnitPrice, CustomerID, Country, Revenue)
            VALUES %s
        """

        execute_values(cursor, insert_query, records, page_size=5000) 
        connection.commit()
        logger.info(
            "Inserted %s records into 'retail_transactions'.", cursor.rowcount
        )
    except Exception:
        logger.exception("Error loading data into the database.")
        if connection is not None:
            connection.rollback()
        raise
    finally:
        if cursor is not None:
            cursor.close()
        if connection is not None:
            connection.close()
            logger.info("Database connection closed.")


if __name__ == "__main__":
    main()
