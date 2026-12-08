import logging

import pandas as pd


def validate_data(customers_df, products_df, orders_df):
    """
    Validate customers, products and orders.
    Separate valid records from rejected records
    and provide a reason for every rejection.
    """

    # Work with independent copies
    customers = customers_df.copy()
    products = products_df.copy()
    orders = orders_df.copy()

    # Helper function to record rejection reasons
    def create_rejection_reasons(df, checks):
        reasons = pd.Series("", index=df.index, dtype="object")

        for condition, message in checks:
            reasons.loc[condition] = reasons.loc[condition].apply(
                lambda existing: (
                    f"{existing}; {message}" if existing else message
                )
            )

        return reasons

    # 1. Validate customers
    customer_checks = [
        (customers["customer_id"].isna(), "Missing customer ID"),
        (
            customers["customer_id"].notna()
            & (customers["customer_id"] % 1 != 0),
            "Customer ID must be a whole number"
        ),
        (customers["first_name"].isna(), "Missing first name"),
        (customers["last_name"].isna(), "Missing last name"),
        (customers["email"].isna(), "Missing email"),
        (customers["city"].isna(), "Missing city"),
        (customers["country"].isna(), "Missing country"),
        (customers["signup_date"].isna(), "Invalid or missing signup date"),
        (
            ~customers["email"].str.match(
                r"^[^@\s]+@[^@\s]+\.[^@\s]+$", na=False
            ),
            "Invalid email"
        ),
        (
            customers["customer_id"].duplicated(keep="first"),
            "Duplicate customer ID"
        ),
        (
            customers["email"].duplicated(keep="first"),
            "Duplicate email"
        ),
    ]

    customer_reasons = create_rejection_reasons(
        customers, customer_checks
    )

    valid_customers = customers.loc[customer_reasons == ""].copy()
    rejected_customers = customers.loc[customer_reasons != ""].copy()

    rejected_customers["rejection_reason"] = customer_reasons[
        customer_reasons != ""
    ]

    # 2. Validate products
    product_checks = [
        (products["product_id"].isna(), "Missing product ID"),
        (
            products["product_id"].notna()
            & (products["product_id"] % 1 != 0),
            "Product ID must be a whole number"
        ),
        (products["product_name"].isna(), "Missing product name"),
        (products["category"].isna(), "Missing category"),
        (products["price"].isna(), "Missing or invalid price"),
        (products["price"] <= 0, "Price must be greater than zero"),
        (products["stock_quantity"].isna(), "Missing stock quantity"),
        (products["stock_quantity"] < 0, "Stock cannot be negative"),
        (
            products["stock_quantity"].notna()
            & (products["stock_quantity"] % 1 != 0),
            "Stock quantity must be a whole number"
        ),
        (
            products["product_id"].duplicated(keep="first"),
            "Duplicate product ID"
        ),
        (
            products.assign(
                _name_key=products["product_name"].str.strip().str.casefold(),
                _category_key=products["category"].str.strip().str.casefold()
            ).duplicated(
                subset=["_name_key", "_category_key"],
                keep="first"
            ),
            "Duplicate product name and category"
        ),
    ]

    product_reasons = create_rejection_reasons(
        products, product_checks
    )

    valid_products = products.loc[product_reasons == ""].copy()
    rejected_products = products.loc[product_reasons != ""].copy()

    rejected_products["rejection_reason"] = product_reasons[
        product_reasons != ""
    ]

    # 3. Validate orders
    valid_customer_ids = valid_customers["customer_id"]
    valid_product_ids = valid_products["product_id"]

    order_checks = [
        (orders["order_id"].isna(), "Missing order ID"),
        (
            orders["order_id"].notna()
            & (orders["order_id"] % 1 != 0),
            "Order ID must be a whole number"
        ),
        (orders["customer_id"].isna(), "Missing customer ID"),
        (
            orders["customer_id"].notna()
            & (orders["customer_id"] % 1 != 0),
            "Customer ID in orders must be a whole number"
        ),
        (orders["product_id"].isna(), "Missing product ID"),
        (
            orders["product_id"].notna()
            & (orders["product_id"] % 1 != 0),
            "Product ID in orders must be a whole number"
        ),
        (orders["quantity"].isna(), "Missing or invalid quantity"),
        (orders["quantity"] <= 0, "Quantity must be greater than zero"),
        (
            orders["quantity"].notna()
            & (orders["quantity"] % 1 != 0),
            "Quantity must be a whole number"
        ),
        (orders["order_date"].isna(), "Invalid or missing order date"),
        (orders["order_status"].isna(), "Missing order status"),
        (
            ~orders["order_status"].isin(
                ["Completed", "Pending", "Cancelled"]
            ),
            "Invalid order status"
        ),
        (
            orders["order_id"].duplicated(keep="first"),
            "Duplicate order ID"
        ),
        (
            ~orders["customer_id"].isin(valid_customer_ids),
            "Customer does not exist or failed validation"
        ),
        (
            ~orders["product_id"].isin(valid_product_ids),
            "Product does not exist or failed validation"
        ),
    ]

    order_reasons = create_rejection_reasons(orders, order_checks)

    valid_orders = orders.loc[order_reasons == ""].copy()
    rejected_orders = orders.loc[order_reasons != ""].copy()

    rejected_orders["rejection_reason"] = order_reasons[
        order_reasons != ""
    ]

    logging.info("Data validation completed successfully")

    return (
        valid_customers,
        rejected_customers,
        valid_products,
        rejected_products,
        valid_orders,
        rejected_orders
    )
