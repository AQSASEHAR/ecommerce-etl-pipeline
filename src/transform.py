
import pandas as pd


def transform_data(customers_df, products_df, orders_df):
    """
    Standardize and transform the raw e-commerce datasets.
    """

    # Work on copies so the original data remains unchanged
    customers = customers_df.copy()
    products = products_df.copy()
    orders = orders_df.copy()

    # -------------------------
    # Transform customers
    # -------------------------

    customers["first_name"] = customers["first_name"].str.strip().str.title()
    customers["last_name"] = customers["last_name"].str.strip().str.title()
    customers["email"] = customers["email"].str.strip().str.lower()
    customers["city"] = customers["city"].str.strip().str.title()
    customers["country"] = customers["country"].str.strip().str.title()

    customers["signup_date"] = pd.to_datetime(
        customers["signup_date"], errors="coerce"
    )

    # -------------------------
    # Transform products
    # -------------------------

    products["product_name"] = products["product_name"].str.strip().str.title()
    products["category"] = products["category"].str.strip().str.title()

    products["price"] = pd.to_numeric(
        products["price"], errors="coerce"
    )

    products["stock_quantity"] = pd.to_numeric(
        products["stock_quantity"], errors="coerce"
    )

    # -------------------------
    # Transform orders
    # -------------------------

    orders["quantity"] = pd.to_numeric(
        orders["quantity"], errors="coerce"
    )

    orders["order_date"] = pd.to_datetime(
        orders["order_date"], errors="coerce"
    )

    orders["order_status"] = (
        orders["order_status"].str.strip().str.title()
    )

    print("Data transformation completed successfully!")

    return customers, products, orders
