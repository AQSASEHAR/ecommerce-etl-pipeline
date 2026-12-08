
# E-commerce ETL Pipeline

## Project Overview

An end-to-end E-commerce ETL (Extract, Transform, Load) pipeline built using Python, Pandas, and PostgreSQL.

This project extracts customer, product, and order data from CSV files, cleans and standardizes the data, applies data quality validation rules, separates valid and rejected records, and loads validated records into PostgreSQL.

The pipeline supports both a small sample dataset and a larger synthetic dataset to demonstrate data processing and performance testing.

## Architecture

```text
             Raw CSV Files
                   |
                   v
                Extract
                   |
                   v
               Transform
                   |
                   v
                Validate
                   |
          +--------+--------+
          |                 |
          v                 v
    Valid Records     Rejected Records
          |                 |
          v                 v
      PostgreSQL       Rejected CSVs
```

## Key Features

- Extracts customer, product, and order data from CSV files.
- Cleans and standardizes text, dates, and numeric values.
- Identifies missing values, duplicate records, invalid emails, and invalid prices.
- Validates customer and product references in orders.
- Separates valid and rejected records with rejection reasons.
- Loads validated records into PostgreSQL using SQLAlchemy.
- Implements logging and exception handling.
- Supports multiple datasets through a configurable pipeline.
- Generates synthetic datasets for larger-scale testing.
- Includes automated unit tests using pytest.
- Provides SQL analytics for business insights.
- Measures pipeline execution time.

## Technologies Used

- Python 3.12
- Pandas
- PostgreSQL
- SQLAlchemy
- Psycopg
- python-dotenv
- pytest
- SQL
- Git and GitHub

## Project Structure

```text
ecommerce-etl-pipeline/
|
├── data/
│   ├── raw/
│   ├── generated/
│   ├── processed/
│   ├── processed_raw/
│   ├── processed_generated/
│   ├── rejected/
│   ├── rejected_raw/
│   └── rejected_generated/
|
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   └── main.py
|
├── scripts/
│   ├── generate_data.py
│   └── performance_test.py
|
├── sql/
│   ├── schema.sql
│   └── analytics.sql
|
├── tests/
│   ├── test_transform.py
│   └── test_validate.py
|
├── logs/
├── .env.example
├── .gitignore
├── pytest.ini
├── requirements.txt
├── requirements-dev.txt
└── README.md
```

## Data Quality Checks

The pipeline applies validation rules to identify:

- Missing customer and product information.
- Invalid email formats.
- Duplicate customer, product, and order records.
- Missing or invalid dates.
- Negative prices and invalid quantities.
- Fractional IDs and quantities where whole numbers are required.
- Fractional stock quantities where whole numbers are required.
- Unsupported order statuses.
- Orders referencing unknown or invalid customers and products.

Rejected records are saved separately with explanations for each rejection.

## Pipeline Results

### 1. Original Sample Dataset

The original dataset contains 33 records.

| Dataset | Raw Records | Valid Records | Rejected Records |
|---|---:|---:|---:|
| Customers | 10 | 7 | 3 |
| Products | 10 | 7 | 3 |
| Orders | 13 | 6 | 7 |
| **Total** | **33** | **20** | **13** |

### 2. Generated Dataset

A Python script generates a larger synthetic dataset containing 11,100 records.

| Dataset | Raw Records | Valid Records | Rejected Records |
|---|---:|---:|---:|
| Customers | 1,000 | 999 | 1 |
| Products | 100 | 99 | 1 |
| Orders | 10,000 | 9,883 | 117 |
| **Total** | **11,100** | **10,981** | **119** |

The generated dataset includes intentional data quality issues, including invalid email formats, negative prices, and invalid order quantities. Referential integrity validation can also reject orders referencing invalid records.

### 3. PostgreSQL Loading Results

The generated dataset successfully loaded the following valid records into PostgreSQL:

| Table | Records Loaded |
|---|---:|
| customers | 999 |
| products | 99 |
| orders | 9,883 |
| **Total** | **10,981** |

Database record counts were verified using SQL queries.

## Performance Testing

Pipeline execution time was measured using Python's `time.perf_counter()`.

| Dataset | Records Processed | Execution Time |
|---|---:|---:|
| Original sample | 33 | 0.52 seconds |
| Generated dataset | 11,100 | 0.85 seconds |

These are single-run measurements of the complete pipeline, including PostgreSQL loading. Actual execution times may vary depending on system resources and database performance.

## SQL Analytics

The project includes SQL queries in `sql/analytics.sql` to demonstrate business analysis using the loaded PostgreSQL tables.

The 10 analytical queries cover:

1. Total revenue by product.
2. Total revenue by product category.
3. Monthly revenue.
4. Top five customers by estimated spending.
5. Order count and quantity by order status.
6. Daily order trends.
7. Customers who have never placed an order.
8. Products that have never been ordered.
9. Average order value for completed orders.
10. Revenue by order status.

**Note:** Revenue calculations use the current product price multiplied by order quantity. They represent estimated revenue rather than historical transaction prices. Queries 1–4 and 9 include completed orders only, while Query 10 compares estimated order values across all order statuses, including pending and cancelled orders.

## Automated Testing

Automated tests are implemented using pytest to verify data transformation and validation logic.

The test suite currently includes 14 tests covering:

- Customer text standardization and whitespace handling.
- Numeric data conversion and ID normalization.
- Product name capitalization preservation.
- Valid record acceptance.
- Invalid email rejection.
- Duplicate product detection (case-insensitive).
- Negative and fractional quantity rejection.
- Unsupported order status rejection.
- Fractional customer and product ID rejection.
- Fractional stock quantity rejection.
- Integration between data transformation and validation.

**Latest test result: 14 passed.**

Run the tests using:

```bash
python -m pytest -v
```

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/AQSASEHAR/ecommerce-etl-pipeline.git

cd ecommerce-etl-pipeline
```

### 2. Create a virtual environment

Linux / WSL:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
python -m pip install -r requirements-dev.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and update your local PostgreSQL credentials.

Never commit your actual `.env` file or database password to GitHub.

### 5. Create the PostgreSQL database

Create a database named:

```text
ecommerce_db
```

Execute the SQL statements in:

```text
sql/schema.sql
```

This creates the required database tables and constraints.

### 6. Run the original sample dataset

```bash
python -m src.main raw
```

### 7. Generate synthetic data

```bash
python scripts/generate_data.py
```

### 8. Run the generated dataset

```bash
python -m src.main generated
```

**Important:** Each pipeline run truncates existing records in the target tables before loading new records. Running the generated dataset replaces the sample records in PostgreSQL.

### 9. Run performance testing

```bash
python scripts/performance_test.py
```

### 10. Run unit tests

```bash
python -m pytest -v
```

## Expected Output

The pipeline generates:

- Processed CSV files in the appropriate `data/processed_*` folders.
- Rejected CSV files in the appropriate `data/rejected_*` folders.
- PostgreSQL tables containing validated records.
- Execution logs in `logs/`.

## Learning Outcomes

This project demonstrates practical understanding of:

- ETL pipeline development.
- Python modular programming.
- Pandas data manipulation.
- Data cleaning and validation.
- Data quality management.
- Relational database design.
- Python-to-PostgreSQL connectivity.
- SQL joins and aggregations.
- Automated unit testing.
- Logging and exception handling.
- Performance measurement.
- Git and GitHub project management.

---

**Project Type:** Data Engineering Portfolio Project

**Status:** Completed core ETL, testing, performance measurement, and SQL analytics.
