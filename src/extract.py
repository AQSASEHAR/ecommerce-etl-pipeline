
import pandas as pd
from pathlib import Path


def extract_data():
    """
    Read raw e-commerce CSV files into Pandas DataFrames.
    """

    # Find the main project folder
    project_root = Path(__file__).resolve().parent.parent

    # Define the raw data folder
    raw_data_folder = project_root / "data" / "raw"

    # Read customers data
    customers_df = pd.read_csv(raw_data_folder / "customers.csv")

    # Read products data
    products_df = pd.read_csv(raw_data_folder / "products.csv")

    # Read orders data
    orders_df = pd.read_csv(raw_data_folder / "orders.csv")

    print("Data extraction completed successfully!")

    return customers_df, products_df, orders_df
