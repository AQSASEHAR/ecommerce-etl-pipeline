
import os

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine


def get_engine():
    """
    Create a connection to the PostgreSQL database.
    """

    # Load database settings from the .env file
    load_dotenv()

    # Build the database connection URL safely
    connection_url = URL.create(
        drivername="postgresql+psycopg",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "5432")),
        database=os.getenv("DB_NAME")
    )

    # Create the SQLAlchemy engine
    engine = create_engine(connection_url)

    return engine


def load_data(customers_df, products_df, orders_df):
    """
    Load valid DataFrames into PostgreSQL.
    """

    engine = get_engine()

    try:
        # Load customers first
        customers_df.to_sql(
            name="customers",
            con=engine,
            if_exists="replace",
            index=False
        )

        # Load products
        products_df.to_sql(
            name="products",
            con=engine,
            if_exists="replace",
            index=False
        )

        # Load orders
        orders_df.to_sql(
            name="orders",
            con=engine,
            if_exists="replace",
            index=False
        )

        print("Data loading completed successfully!")

    finally:
        # Close database connections
        engine.dispose()
