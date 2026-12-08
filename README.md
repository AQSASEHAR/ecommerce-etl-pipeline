# E-commerce ETL Pipeline

## Project Overview

This project implements an end-to-end ETL (Extract, Transform, Load) pipeline using Python, Pandas, and PostgreSQL.

The pipeline processes raw e-commerce customer, product, and order data, standardizes inconsistent values, validates data quality, separates valid and rejected records, and loads validated data into a PostgreSQL database.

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
     +--------------------+
     |                    |
     v                    v
Valid Records       Rejected Records
     |                    |
     v                    v
PostgreSQL          Rejected CSV Files
```

## Key Features

- Extracts customer, product, and order data from CSV files.
- Cleans and standardizes text, dates, and numeric values.
- Identifies missing values, duplicate records, invalid emails, and invalid prices.
- Validates customer and product references in orders.
- Separates valid and rejected records with rejection reasons.
- Loads validated datasets into PostgreSQL using SQLAlchemy.
- Implements logging and exception handling.
- Uses a modular Python project structure.

## Technologies Used

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- Psycopg
- python-dotenv
- Git and GitHub

## Project Structure

```text
ecommerce-etl-pipeline/
|
├── data/
│   ├── raw/
│   ├── processed/
│   └── rejected/
|
├── src/
│   ├── extract.py
│   ├── transform.py
│   ├── validate.py
│   ├── load.py
│   └── main.py
|
├── config/
├── logs/
├── tests/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Data Quality Checks

The pipeline checks:

- Missing customer and product information.
- Invalid email formats.
- Duplicate customer, product, and order records.
- Missing or invalid dates.
- Negative prices and invalid quantities.
- Orders referencing unknown or invalid customers and products.

Rejected records are saved separately with explanations for each rejection.

## Pipeline Results

The sample dataset contains 33 raw records.

| Dataset | Raw Records | Valid Records | Rejected Records |
|---|---:|---:|---:|
| Customers | 10 | 7 | 3 |
| Products | 10 | 7 | 3 |
| Orders | 13 | 6 | 7 |
| **Total** | **33** | **20** | **13** |

## Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/AQSASEHAR/ecommerce-etl-pipeline.git
cd ecommerce-etl-pipeline
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

On Windows:

```powershell
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Copy `.env.example` to `.env` and update the database credentials.

### 5. Create the PostgreSQL database

Create a database named `ecommerce_db` in PostgreSQL.

### 6. Run the pipeline

```bash
python -m src.main
```

## Expected Output

The pipeline generates:

- Cleaned CSV files in `data/processed/`.
- Rejected CSV files in `data/rejected/`.
- PostgreSQL tables containing validated records.
- Execution logs in `logs/`.

## Learning Outcomes

This project demonstrates practical understanding of:

- ETL pipeline development.
- Python modular programming.
- Data cleaning and validation.
- Relational databases and SQL.
- Python-to-PostgreSQL connectivity.
- Error handling and logging.

---

**Project Type:** Data Engineering Portfolio Project