import pandas as pd
from pathlib import Path
from src.logger_config import get_logger

logger = get_logger(__name__)
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "Online Retail.xlsx"

def ingest_data() -> pd.DataFrame:
    """Load the retail dataset from the Excel file."""

    try:
        data = pd.read_excel(INPUT_FILE)

        logger.info(
            f"Data loaded successfully: {len(data)} rows "
            f"and {len(data.columns)} columns."
        )

        return data

    except Exception as e:
        logger.exception("Error occurred during data ingestion.")
        raise ValueError(f"Error reading input file: {e}") from e

def main() -> None:
    """Load the retail dataset and display the available columns."""
    try:
        data = ingest_data()
        print("Available rows:", len(data))
        print("Available columns:", list(data.columns))
    except Exception:
        logger.exception("Failed to display ingested data details.")
        raise

if __name__ == "__main__":
    main()    
    
