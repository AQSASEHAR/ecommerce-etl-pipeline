import logging

import pandas as pd


def normalize_id_column(series):
    """
    Convert ID values to numeric nullable integers.
    Invalid values become missing values (NA).
    """

    numeric_ids = pd.to_numeric(series, errors="coerce")

    non_null_ids = numeric_ids.dropna()

    if (non_null_ids % 1 == 0).all():
        return numeric_ids.astype("Int64")

    return numeric_ids


def transform_data(customers_df, products_df, orders_df):
    """
    Standardize and transform the raw e-commerce datasets.
    """

    customers = customers_df.copy()
    products = products_df.copy()
    orders = orders_df.copy()

    # Normalize ID columns
    customers["customer_id"] = normalize_id_column(
        customers["customer_id"]
    )

    products["product_id"] = normalize_id_column(
        products["product_id"]
    )

    orders["order_id"] = normalize_id_column(
        orders["order_id"]
    )

    orders["customer_id"] = normalize_id_column(
        orders["customer_id"]
    )

    orders["product_id"] = normalize_id_column(
        orders["product_id"]
    )

    # Standardize customer text
    customers["first_name"] = customers["first_name"].str.strip().str.title()
    customers["last_name"] = customers["last_name"].str.strip().str.title()
    customers["email"] = customers["email"].str.strip().str.lower()
    customers["city"] = customers["city"].str.strip().str.title()
    customers["country"] = customers["country"].str.strip().str.title()

    # Convert empty customer text values to missing values
    for column in [
        "first_name",
        "last_name",
        "email",
        "city",
        "country"
    ]:
        customers[column] = customers[column].replace("", pd.NA)

    customers["signup_date"] = pd.to_datetime(
        customers["signup_date"], errors="coerce"
    )

    # Standardize product text
    products["product_name"] = products["product_name"].str.strip()
    products["category"] = products["category"].str.strip().str.title()

    # Convert empty product text values to missing values
    for column in ["product_name", "category"]:
        products[column] = products[column].replace("", pd.NA)

    products["price"] = pd.to_numeric(
        products["price"], errors="coerce"
    )

    products["stock_quantity"] = pd.to_numeric(
        products["stock_quantity"], errors="coerce"
    )

    # Standardize order data
    orders["quantity"] = pd.to_numeric(
        orders["quantity"], errors="coerce"
    )

    orders["order_date"] = pd.to_datetime(
        orders["order_date"], errors="coerce"
    )

    orders["order_status"] = (
        orders["order_status"].str.strip().str.title()
    )

    # Convert empty order statuses to missing values
    orders["order_status"] = orders["order_status"].replace("", pd.NA)

    logging.info("Data transformation completed successfully")

    return customers, products, orders
