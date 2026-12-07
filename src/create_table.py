import os

from src.db_connection import create_connection
from src.logger_config import get_logger

logger = get_logger(__name__)


def main() -> None:
    connection = None
    cursor = None

    try:
        connection = create_connection(
            db=os.getenv("DB_NAME"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            host=os.getenv("DB_HOST"),
            port=os.getenv("DB_PORT"),
        )

        if connection is None:
            logger.error("Failed to connect to the database; table was not created.")
            return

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
            Country VARCHAR(50),
            Revenue NUMERIC(12, 2)
        );
        """
        cursor.execute(create_table_query)
        connection.commit()
        logger.info("Table 'retail_transactions' created successfully.")
    except Exception:
        logger.exception("Error creating the retail_transactions table.")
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
