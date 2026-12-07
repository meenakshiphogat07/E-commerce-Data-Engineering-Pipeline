from pathlib import Path

from src.ingestion.ingest_data import ingest_data
from src.logger_config import get_logger
from src.transformation.clean_data import clean_data

logger = get_logger(__name__)


def main() -> None:
    try:
        logger.info("Starting data transformation pipeline")

        # Step 1: Ingest raw data
        data = ingest_data()
        logger.info("Raw data loaded successfully")

        # Step 2: Clean data
        logger.info("Starting data cleaning")
        cleaned_data = clean_data(data)
        logger.info("Data cleaning completed")

        # Step 3: Calculate revenue and normalize identifier columns
        cleaned_data["Revenue"] = cleaned_data["Quantity"] * cleaned_data["UnitPrice"]
        cleaned_data["InvoiceNo"] = cleaned_data["InvoiceNo"].astype("string")
        cleaned_data["StockCode"] = cleaned_data["StockCode"].astype("string")
        cleaned_data["Description"] = cleaned_data["Description"].astype("string")

        # Step 4: Display data quality and transformation details
        print(f"Rows before cleaning: {len(data)}")
        print(f"Columns before cleaning: {len(data.columns)}")
        print(f"Rows after cleaning: {len(cleaned_data)}")
        print(f"Columns after cleaning: {len(cleaned_data.columns)}")
        print(f"Rows removed: {len(data) - len(cleaned_data)}")

        print("\nFirst 5 transformed records:")
        print(cleaned_data[["Quantity", "UnitPrice", "Revenue"]].head())
        print(f"\nTotal revenue: {cleaned_data['Revenue'].sum():.2f}")
        print("\nData types before saving:")
        print(cleaned_data.dtypes)

        # Step 5: Create output directory
        output_dir = Path("data/processed")
        output_dir.mkdir(parents=True, exist_ok=True)

        # Step 6: Save as Parquet
        logger.info("Saving transformed data")
        output_file = output_dir / "retail_cleaned.parquet"
        cleaned_data.to_parquet(output_file, index=False)
        logger.info("Transformed data saved successfully: %s", output_file)
        print(f"\nParquet file saved successfully: {output_file}")
    except Exception:
        logger.exception("Data transformation pipeline failed.")
        raise


if __name__ == "__main__":
    main()
