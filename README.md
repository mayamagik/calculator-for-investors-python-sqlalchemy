
# Calculator for Investors

A Python-based command-line application for managing company data,
calculating financial indicators and ranking companies according to
financial performance criteria.

This project was developed as part of the Hyperskill learning platform
to practise database management, SQLAlchemy ORM, data processing and
financial calculations.

## Technologies

- Python
- SQLAlchemy ORM
- SQLite
- SQL
- CSV
- Git

## Features

### Database Initialization

- Read and process financial and company data from CSV files.
- Handle missing values and convert them to None.
- Create SQLite database tables using SQLAlchemy ORM.
- Populate database tables with company and financial records.

### CRUD Operations

- Create companies and their corresponding financial records.
- Search for companies by full or partial name.
- Retrieve and display financial indicators.
- Update existing financial records.
- Delete companies and their associated financial records.
- List all companies ordered by ticker.

### Financial Analysis

The application calculates the following financial indicators,
using the formulas specified in the project:

| Indicator | Formula |
|---|---|
| P/E | Market price / Net profit |
| P/S | Market price / Sales |
| P/B | Market price / Assets |
| ND/EBITDA | Net debt / EBITDA |
| ROE | Net profit / Equity |
| ROA | Net profit / Assets |
| L/A | Liabilities / Assets |

Missing values and division by zero are handled to prevent
calculation errors.

### Company Rankings

Display the top ten companies based on:

- Net Debt to EBITDA (ND/EBITDA)
- Return on Equity (ROE)
- Return on Assets (ROA)

Financial ratios are calculated directly through SQLAlchemy
queries, sorted in descending order and limited to ten results.

## Database Structure

The SQLite database consists of two tables.

### companies

| Column | Data type |
|---|---|
| ticker | String, Primary Key |
| name | String |
| sector | String |

### financial

| Column | Data type |
|---|---|
| ticker | String, Primary Key |
| ebitda | Float |
| sales | Float |
| net_profit | Float |
| market_price | Float |
| net_debt | Float |
| assets | Float |
| equity | Float |
| cash_equivalents | Float |
| liabilities | Float |

The two tables are logically connected through the company ticker.

## Installation and Usage

Install the required dependency:

```bash
pip install SQLAlchemy
```

To initialize a new database from the CSV files:

```bash
python -c "from main import initialize_database; initialize_database()"
```

This initialization requires companies.csv and financial.csv
in the working directory and should only be performed on a
new database.

Start the application:

```bash
python main.py
```

### Main Menu

```text
Welcome to the Investor Program!

MAIN MENU
0 Exit
1 CRUD operations
2 Show top ten companies by criteria

Enter an option:
```

## Skills Practised

- Object-relational mapping (ORM)
- Database modelling and primary keys
- SQLAlchemy engines and sessions
- Database transactions and data persistence
- CRUD operations
- SQL queries using SQLAlchemy
- Filtering, sorting and limiting query results
- Financial ratio calculations
- CSV file processing and data cleaning
- Handling missing values and division by zero
- Functional decomposition and reusable helper functions
- Command-line interface development
- Debugging and automated testing
- Dependency management in virtual environments
- Test data isolation and database restoration

## Project Background

This project was completed as a practical learning exercise
on Hyperskill.

Its main objective is to strengthen Python programming,
relational database management and ORM skills through
a financial data analysis application.

The application is intended for educational purposes,
not professional investment advice.
