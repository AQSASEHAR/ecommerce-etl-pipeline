
import logging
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


def main():
    """
    Run the complete e-commerce ETL pipeline.
    """

    project_root = Path(__file__).resolve().parent.parent
    setup_logging(project_root)

    logging.info("========== E-COMMERCE ETL PIPELINE STARTED ==========")

    try:
        # STEP 1: Extract
        customers, products, orders = extract_data()
        logging.info(
            "Extracted customers=%s, products=%s, orders=%s",
            len(customers), len(products), len(orders)
        )

        # STEP 2: Transform
        customers, products, orders = transform_data(
            customers, products, orders
        )

        # STEP 3: Validate
        (
            valid_customers,
            rejected_customers,
            valid_products,
            rejected_products,
            valid_orders,
            rejected_orders
        ) = validate_data(customers, products, orders)

        # STEP 4: Save processed data
        processed_folder = project_root / "data" / "processed"

        save_data(valid_customers, processed_folder, "customers.csv")
        save_data(valid_products, processed_folder, "products.csv")
        save_data(valid_orders, processed_folder, "orders.csv")

        # STEP 5: Save rejected data
        rejected_folder = project_root / "data" / "rejected"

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
        load_data(
            valid_customers,
            valid_products,
            valid_orders
        )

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
    main()
