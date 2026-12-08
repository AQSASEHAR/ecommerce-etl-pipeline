
import random
from pathlib import Path

import pandas as pd


def generate_data():
    # Make results reproducible
    random.seed(42)

    # Find project folder
    project_root = Path(__file__).resolve().parent.parent

    # Create output folder
    output_folder = project_root / "data" / "generated"
    output_folder.mkdir(parents=True, exist_ok=True)

    # Generate customers
    customers = []

    for customer_id in range(1, 1001):
        customers.append({
            "customer_id": customer_id,
            "first_name": f"First{customer_id}",
            "last_name": f"Last{customer_id}",
            "email": f"customer{customer_id}@example.com",
            "city": random.choice(["London", "New York", "Karachi", "Lahore"]),
            "country": random.choice(["UK", "USA", "Pakistan"]),
            "signup_date": "2025-01-15"
        })

    customers_df = pd.DataFrame(customers)

    # Generate products
    products = []

    for product_id in range(1, 101):
        products.append({
            "product_id": product_id,
            "product_name": f"Product {product_id}",
            "category": random.choice(["Electronics", "Clothing", "Books"]),
            "price": round(random.uniform(10, 500), 2),
            "stock_quantity": random.randint(0, 100)
        })

    products_df = pd.DataFrame(products)

    # Generate orders
    orders = []

    for order_id in range(1, 10001):
        orders.append({
            "order_id": order_id,
            "customer_id": random.randint(1, 1000),
            "product_id": random.randint(1, 100),
            "quantity": random.randint(1, 5),
            "order_date": "2025-06-01",
            "order_status": random.choice(
                ["Completed", "Pending", "Cancelled"]
            )
        })

    orders_df = pd.DataFrame(orders)

    # Introduce intentional data-quality issues
    customers_df.loc[0, "email"] = "invalid-email"
    products_df.loc[0, "price"] = -50
    orders_df.loc[0, "quantity"] = -2

    # Save CSV files
    customers_df.to_csv(output_folder / "customers.csv", index=False)
    products_df.to_csv(output_folder / "products.csv", index=False)
    orders_df.to_csv(output_folder / "orders.csv", index=False)

    print("Synthetic data generated successfully!")
    print(f"Output folder: {output_folder}")
    print(f"Customers: {len(customers_df)}")
    print(f"Products: {len(products_df)}")
    print(f"Orders: {len(orders_df)}")


if __name__ == "__main__":
    generate_data()
