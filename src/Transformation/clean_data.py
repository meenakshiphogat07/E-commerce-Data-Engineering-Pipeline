"""Remove duplicate rows and records without a product description."""

from pathlib import Path

import pandas as pd
from src.logger_config import get_logger

logger = get_logger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "Online Retail.xlsx"


def clean_data(data: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with duplicate rows and missing descriptions removed."""
    try:
        cleaned_data = data.drop_duplicates()
        cleaned_data = cleaned_data.dropna(subset=["Description"])
        cleaned_data = cleaned_data.dropna(subset=["InvoiceNo"])
        logger.info("Data cleaning completed: %s rows remain.", len(cleaned_data))
        return cleaned_data
    except Exception:
        logger.exception("Error occurred during data cleaning.")
        raise


def main() -> None:
    """Load the retail data, clean it, and report the existing checks."""
    try:
        data = pd.read_excel(INPUT_FILE)
        cleaned_data = clean_data(data)

        print(f"Rows before cleaning: {len(data)}")
        print(f"Rows after cleaning: {len(cleaned_data)}")
        print(
            "Rows with missing customer IDs after cleaning: "
            f"{cleaned_data['CustomerID'].isna().sum()}"
        )
    except Exception:
        logger.exception("Failed to run the data cleaning script.")
        raise


if __name__ == "__main__":
    main()
