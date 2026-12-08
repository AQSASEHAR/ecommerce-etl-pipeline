
import pandas as pd

from src.transform import transform_data
from src.validate import validate_data


def create_test_data():
    customers = pd.DataFrame({
        "customer_id": [1, 2],
        "first_name": ["Ali", "Sara"],
        "last_name": ["Khan", "Ahmed"],
        "email": ["ali@example.com", "sara@example.com"],
        "city": ["Lahore", "Karachi"],
        "country": ["Pakistan", "Pakistan"],
        "signup_date": pd.to_datetime(["2025-01-10", "2025-02-15"])
    })

    products = pd.DataFrame({
        "product_id": [101, 102],
        "product_name": ["Laptop", "Mouse"],
        "category": ["Electronics", "Electronics"],
        "price": [1200.00, 25.50],
        "stock_quantity": [15, 100]
    })

    orders = pd.DataFrame({
        "order_id": [1001, 1002],
        "customer_id": [1, 2],
        "product_id": [101, 102],
        "quantity": [1, 2],
        "order_date": pd.to_datetime(["2025-10-01", "2025-10-02"]),
        "order_status": ["Completed", "Pending"]
    })

    return customers, products, orders


def test_validate_accepts_valid_records():
    customers, products, orders = create_test_data()

    result = validate_data(customers, products, orders)

    valid_customers, rejected_customers = result[0], result[1]
    valid_products, rejected_products = result[2], result[3]
    valid_orders, rejected_orders = result[4], result[5]

    assert len(valid_customers) == 2
    assert len(rejected_customers) == 0
    assert len(valid_products) == 2
    assert len(rejected_products) == 0
    assert len(valid_orders) == 2
    assert len(rejected_orders) == 0


def test_validate_rejects_negative_quantity():
    customers, products, orders = create_test_data()

    orders.loc[0, "quantity"] = -1

    result = validate_data(customers, products, orders)

    valid_orders = result[4]
    rejected_orders = result[5]

    assert len(valid_orders) == 1
    assert len(rejected_orders) == 1
    assert "Quantity must be greater than zero" in (
        rejected_orders.iloc[0]["rejection_reason"]
    )


def test_validate_rejects_invalid_email():
    customers, products, orders = create_test_data()

    customers.loc[0, "email"] = "invalid-email"

    result = validate_data(customers, products, orders)

    valid_customers = result[0]
    rejected_customers = result[1]

    assert len(valid_customers) == 1
    assert len(rejected_customers) == 1
    assert "Invalid email" in (
        rejected_customers.iloc[0]["rejection_reason"]
    )


def test_validate_detects_product_duplicates_case_insensitively():
    customers, products, orders = create_test_data()

    duplicate_product = products.iloc[[0]].copy()
    duplicate_product["product_id"] = 103
    duplicate_product["product_name"] = "laptop"
    duplicate_product["category"] = "electronics"

    products = pd.concat(
        [products, duplicate_product],
        ignore_index=True
    )

    result = validate_data(customers, products, orders)

    valid_products = result[2]
    rejected_products = result[3]

    assert len(valid_products) == 2
    assert len(rejected_products) == 1
    assert "Duplicate product name and category" in (
        rejected_products.iloc[0]["rejection_reason"]
    )


def test_validate_rejects_fractional_quantity():
    customers, products, orders = create_test_data()

    orders["quantity"] = orders["quantity"].astype(float)
    orders.loc[0, "quantity"] = 1.5

    result = validate_data(customers, products, orders)

    valid_orders = result[4]
    rejected_orders = result[5]

    assert len(valid_orders) == 1
    assert len(rejected_orders) == 1
    assert "Quantity must be a whole number" in (
        rejected_orders.iloc[0]["rejection_reason"]
    )


def test_validate_rejects_unsupported_order_status():
    customers, products, orders = create_test_data()

    orders.loc[0, "order_status"] = "Shipped"

    result = validate_data(customers, products, orders)

    valid_orders = result[4]
    rejected_orders = result[5]

    assert len(valid_orders) == 1
    assert len(rejected_orders) == 1
    assert "Invalid order status" in (
        rejected_orders.iloc[0]["rejection_reason"]
    )


def test_validate_rejects_fractional_customer_id():
    customers = pd.DataFrame({
        "customer_id": [101.5],
        "first_name": ["Ali"],
        "last_name": ["Khan"],
        "email": ["ali@example.com"],
        "city": ["Lahore"],
        "country": ["Pakistan"],
        "signup_date": [pd.Timestamp("2025-01-10")]
    })

    products = pd.DataFrame({
        "product_id": [201],
        "product_name": ["Laptop"],
        "category": ["Electronics"],
        "price": [1200.00],
        "stock_quantity": [15]
    })

    orders = pd.DataFrame({
        "order_id": [1001],
        "customer_id": [101.5],
        "product_id": [201],
        "quantity": [1],
        "order_date": [pd.Timestamp("2025-10-01")],
        "order_status": ["Completed"]
    })

    result = validate_data(customers, products, orders)

    rejected_customers = result[1]

    assert len(rejected_customers) == 1
    assert "Customer ID must be a whole number" in (
        rejected_customers.iloc[0]["rejection_reason"]
    )


def test_validate_rejects_fractional_product_id():
    customers = pd.DataFrame({
        "customer_id": [101],
        "first_name": ["Ali"],
        "last_name": ["Khan"],
        "email": ["ali@example.com"],
        "city": ["Lahore"],
        "country": ["Pakistan"],
        "signup_date": [pd.Timestamp("2025-01-10")]
    })

    products = pd.DataFrame({
        "product_id": [201.5],
        "product_name": ["Laptop"],
        "category": ["Electronics"],
        "price": [1200.00],
        "stock_quantity": [15]
    })

    orders = pd.DataFrame({
        "order_id": [1001],
        "customer_id": [101],
        "product_id": [201.5],
        "quantity": [1],
        "order_date": [pd.Timestamp("2025-10-01")],
        "order_status": ["Completed"]
    })

    result = validate_data(customers, products, orders)

    rejected_products = result[3]

    assert len(rejected_products) == 1
    assert "Product ID must be a whole number" in (
        rejected_products.iloc[0]["rejection_reason"]
    )


def test_validate_rejects_fractional_stock_quantity():
    customers, products, orders = create_test_data()

    products["stock_quantity"] = products["stock_quantity"].astype(float)
    products.loc[0, "stock_quantity"] = 2.5

    result = validate_data(customers, products, orders)

    valid_products = result[2]
    rejected_products = result[3]

    assert len(valid_products) == 1
    assert len(rejected_products) == 1
    assert "Stock quantity must be a whole number" in (
        rejected_products.iloc[0]["rejection_reason"]
    )


def test_validate_rejects_whitespace_only_customer_fields():
    customers, products, orders = create_test_data()

    customers.loc[0, "first_name"] = "   "

    transformed_customers, transformed_products, transformed_orders = (
        transform_data(customers, products, orders)
    )

    result = validate_data(
        transformed_customers,
        transformed_products,
        transformed_orders
    )

    valid_customers = result[0]
    rejected_customers = result[1]

    assert len(valid_customers) == 1
    assert len(rejected_customers) == 1
    assert "Missing first name" in (
        rejected_customers.iloc[0]["rejection_reason"]
    )
