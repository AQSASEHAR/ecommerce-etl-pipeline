
import pandas as pd

from src.transform import transform_data


def test_transform_standardizes_customer_text():
    customers = pd.DataFrame({
        "customer_id": [1],
        "first_name": [" ali "],
        "last_name": [" khan "],
        "email": [" ALI@EXAMPLE.COM "],
        "city": [" lahore "],
        "country": [" pakistan "],
        "signup_date": ["2025-01-10"]
    })

    products = pd.DataFrame({
        "product_id": [1],
        "product_name": ["Laptop"],
        "category": ["Electronics"],
        "price": ["1200.00"],
        "stock_quantity": ["15"]
    })

    orders = pd.DataFrame({
        "order_id": [1],
        "customer_id": [1],
        "product_id": [1],
        "quantity": ["2"],
        "order_date": ["2025-10-01"],
        "order_status": [" completed "]
    })

    transformed_customers, _, _ = transform_data(
        customers, products, orders
    )

    assert transformed_customers.loc[0, "first_name"] == "Ali"
    assert transformed_customers.loc[0, "last_name"] == "Khan"
    assert transformed_customers.loc[0, "email"] == "ali@example.com"
    assert transformed_customers.loc[0, "city"] == "Lahore"


def test_transform_converts_numeric_columns():
    customers = pd.DataFrame({
        "customer_id": [1],
        "first_name": ["Ali"],
        "last_name": ["Khan"],
        "email": ["ali@example.com"],
        "city": ["Lahore"],
        "country": ["Pakistan"],
        "signup_date": ["2025-01-10"]
    })

    products = pd.DataFrame({
        "product_id": [1],
        "product_name": ["Laptop"],
        "category": ["Electronics"],
        "price": ["1200.00"],
        "stock_quantity": ["15"]
    })

    orders = pd.DataFrame({
        "order_id": [1],
        "customer_id": [1],
        "product_id": [1],
        "quantity": ["2"],
        "order_date": ["2025-10-01"],
        "order_status": ["Completed"]
    })

    _, transformed_products, transformed_orders = transform_data(
        customers, products, orders
    )

    assert transformed_products.loc[0, "price"] == 1200.00
    assert transformed_products.loc[0, "stock_quantity"] == 15
    assert transformed_orders.loc[0, "quantity"] == 2
    assert pd.api.types.is_datetime64_any_dtype(
        transformed_orders["order_date"]
    )

def test_transform_preserves_product_name_capitalization():
    customers = pd.DataFrame({
        "customer_id": [1],
        "first_name": ["Ali"],
        "last_name": ["Khan"],
        "email": ["ali@example.com"],
        "city": ["Lahore"],
        "country": ["Pakistan"],
        "signup_date": ["2025-01-10"]
    })

    products = pd.DataFrame({
        "product_id": [1],
        "product_name": [" USB Cable "],
        "category": ["Accessories"],
        "price": ["10.00"],
        "stock_quantity": ["200"]
    })

    orders = pd.DataFrame({
        "order_id": [1],
        "customer_id": [1],
        "product_id": [1],
        "quantity": ["1"],
        "order_date": ["2025-10-01"],
        "order_status": ["Completed"]
    })

    _, transformed_products, _ = transform_data(
        customers, products, orders
    )

    assert transformed_products.loc[0, "product_name"] == "USB Cable"

def test_transform_normalizes_customer_ids():
    customers = pd.DataFrame({
        "customer_id": ["1"],
        "first_name": ["Ali"],
        "last_name": ["Khan"],
        "email": ["ali@example.com"],
        "city": ["Lahore"],
        "country": ["Pakistan"],
        "signup_date": ["2025-01-10"]
    })

    products = pd.DataFrame({
        "product_id": ["101"],
        "product_name": ["Laptop"],
        "category": ["Electronics"],
        "price": ["1200.00"],
        "stock_quantity": ["15"]
    })

    orders = pd.DataFrame({
        "order_id": ["1001"],
        "customer_id": ["1"],
        "product_id": ["101"],
        "quantity": ["2"],
        "order_date": ["2025-10-01"],
        "order_status": ["Completed"]
    })

    transformed_customers, _, transformed_orders = transform_data(
        customers, products, orders
    )

    assert transformed_customers.loc[0, "customer_id"] == 1
    assert transformed_orders.loc[0, "customer_id"] == 1
    assert pd.api.types.is_integer_dtype(
        transformed_customers["customer_id"]
    )
