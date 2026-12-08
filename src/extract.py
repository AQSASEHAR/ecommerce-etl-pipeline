
import logging
from pathlib import Path

import pandas as pd


def extract_data(data_folder="raw"):
    """
    Read raw e-commerce CSV files into Pandas DataFrames.
    """

    # Find the main project folder
    project_root = Path(__file__).resolve().parent.parent

    # Define the raw data folder
    raw_data_folder = project_root / "data" / data_folder

    logging.info("Reading raw customer data")
    customers_df = pd.read_csv(raw_data_folder / "customers.csv")

    logging.info("Reading raw product data")
    products_df = pd.read_csv(raw_data_folder / "products.csv")

    logging.info("Reading raw order data")
    orders_df = pd.read_csv(raw_data_folder / "orders.csv")

    logging.info(
        "Data extraction completed: customers=%s, products=%s, orders=%s",
        len(customers_df),
        len(products_df),
        len(orders_df)
    )

    return customers_df, products_df, orders_df
