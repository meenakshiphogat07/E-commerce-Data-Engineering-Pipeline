"""Display the columns available in the retail dataset."""

from pathlib import Path
from src.transformation.clean_data import clean_data

import pandas as pd
from src.logger_config import get_logger

logger = get_logger(__name__)

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "raw" / "Online Retail.xlsx"

def validate_data(data: pd.DataFrame) -> None:
    """Perform data quality checks on the cleaned dataset."""
    try:
        duplicate_count = data.duplicated().sum()
        missing_description_count = data['Description'].isna().sum()
        missing_invoice_count = data['InvoiceNo'].isna().sum()
        negative_price_count = data[data['UnitPrice'] < 0].shape[0]
        zero_quantity_count = data[data['Quantity'] == 0].shape[0]

        logger.info("Data quality checks completed.")
        print("\nData Quality Report")
        print("-------------------")
        print("Duplicate records:", duplicate_count)
        print("Negative prices:", negative_price_count)
        print("Zero quantities:", zero_quantity_count)
        print("Missing descriptions:", missing_description_count)
        print("Missing invoice numbers:", missing_invoice_count)

        if duplicate_count == 0 and zero_quantity_count == 0:
            logger.info("Data validation passed.")
            print("\nValidation passed")
        else:
            logger.warning("Data validation failed.")
            print("\nValidation failed")

        if negative_price_count > 0:
            logger.warning("Found %s records with negative prices.", negative_price_count)
            print("Warning: Records with negative prices found. Review them.")
    except Exception:
        logger.exception("Error occurred during data validation.")
        raise


def main() -> None:
    """Load the retail dataset and validate data quality."""

    try:
        data = pd.read_excel(INPUT_FILE)
        logger.info("Loaded source data for validation: %s rows.", len(data))

        cleaned_data = clean_data(data)
        validate_data(cleaned_data)
    except Exception:
        logger.exception("Data validation script failed.")
        raise



if __name__ == "__main__":
    main()
