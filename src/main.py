
import logging
import sys
from pathlib import Path

from src.extract import extract_data
from src.transform import transform_data
from src.validate import validate_data
from src.load import load_data


def setup_logging(project_root):
    """
    Configure logging to write messages to a log file
    and display them in the terminal.
    """

    log_folder = project_root / "logs"
    log_folder.mkdir(parents=True, exist_ok=True)

    log_file = log_folder / "etl_pipeline.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler()
        ],
        force=True
    )


def save_data(df, folder, filename):
    """
    Save a DataFrame as a CSV file.
    """

    folder.mkdir(parents=True, exist_ok=True)

    file_path = folder / filename
    df.to_csv(file_path, index=False)

    logging.info("Saved %s records to %s", len(df), file_path)


def main(data_folder="raw"):
    """
    Run the complete e-commerce ETL pipeline.
    """

    project_root = Path(__file__).resolve().parent.parent
    setup_logging(project_root)

    logging.info("========== E-COMMERCE ETL PIPELINE STARTED ==========")
    logging.info("Selected dataset: %s", data_folder)

    try:
        # STEP 1: Extract
        logging.info("STEP 1: Data extraction started")

        customers, products, orders = extract_data(data_folder)

        logging.info(
            "Extraction completed: customers=%s, products=%s, orders=%s",
            len(customers), len(products), len(orders)
        )

        # STEP 2: Transform
        logging.info("STEP 2: Data transformation started")

        customers, products, orders = transform_data(
            customers, products, orders
        )

        logging.info("Data transformation completed successfully")

        # STEP 3: Validate
        logging.info("STEP 3: Data validation started")

        (
            valid_customers,
            rejected_customers,
            valid_products,
            rejected_products,
            valid_orders,
            rejected_orders
        ) = validate_data(customers, products, orders)

        logging.info("Data validation completed successfully")

        # STEP 4: Save processed data
        logging.info("STEP 4: Saving processed data")

        processed_folder = (
            project_root / "data" / f"processed_{data_folder}"
        )

        save_data(valid_customers, processed_folder, "customers.csv")
        save_data(valid_products, processed_folder, "products.csv")
        save_data(valid_orders, processed_folder, "orders.csv")

        # STEP 5: Save rejected data
        logging.info("STEP 5: Saving rejected data")

        rejected_folder = (
            project_root / "data" / f"rejected_{data_folder}"
        )

        save_data(
            rejected_customers, rejected_folder, "rejected_customers.csv"
        )
        save_data(
            rejected_products, rejected_folder, "rejected_products.csv"
        )
        save_data(
            rejected_orders, rejected_folder, "rejected_orders.csv"
        )

        # STEP 6: Load into PostgreSQL
        logging.info("STEP 6: Loading data into PostgreSQL started")

        load_data(
            valid_customers,
            valid_products,
            valid_orders
        )

        logging.info("PostgreSQL loading completed successfully")

        # STEP 7: Display summary
        logging.info("========== PIPELINE SUMMARY ==========")

        logging.info(
            "Customers: valid=%s, rejected=%s",
            len(valid_customers), len(rejected_customers)
        )

        logging.info(
            "Products: valid=%s, rejected=%s",
            len(valid_products), len(rejected_products)
        )

        logging.info(
            "Orders: valid=%s, rejected=%s",
            len(valid_orders), len(rejected_orders)
        )

        logging.info("ETL pipeline completed successfully!")

    except Exception:
        logging.exception("ETL pipeline failed!")
        raise


if __name__ == "__main__":

    selected_folder = (
        sys.argv[1] if len(sys.argv) > 1 else "raw"
    )

    if selected_folder not in ["raw", "generated"]:
        raise ValueError(
            "Invalid dataset. Choose either 'raw' or 'generated'."
        )

    main(selected_folder)
