
import logging
import os

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text


def get_engine():
    """
    Create a connection to the PostgreSQL database.
    """

    load_dotenv()

    required_variables = [
        "DB_USER",
        "DB_PASSWORD",
        "DB_HOST",
        "DB_NAME"
    ]

    missing_variables = [
        variable
        for variable in required_variables
        if not os.getenv(variable)
    ]

    if missing_variables:
        raise ValueError(
            f"Missing database environment variables: {', '.join(missing_variables)}"
        )

    connection_url = URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME")
    )

    return create_engine(connection_url)


def load_data(customers_df, products_df, orders_df):
    """
    Load valid DataFrames into PostgreSQL safely.
    """

    engine = get_engine()

    try:
        with engine.begin() as connection:

            connection.execute(
                text("TRUNCATE TABLE orders, customers, products")
            )

            logging.info("Previous database records cleared")

            customers_df.to_sql(
                name="customers",
                con=connection,
                if_exists="append",
                index=False
            )

            logging.info("Loaded %s customer records", len(customers_df))

            products_df.to_sql(
                name="products",
                con=connection,
                if_exists="append",
                index=False
            )

            logging.info("Loaded %s product records", len(products_df))

            orders_df.to_sql(
                name="orders",
                con=connection,
                if_exists="append",
                index=False
            )

            logging.info("Loaded %s order records", len(orders_df))

        logging.info("Data loading completed successfully")

    finally:
        engine.dispose()
