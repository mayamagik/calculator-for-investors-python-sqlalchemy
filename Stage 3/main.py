
"""
CALCULATOR FOR INVESTORS: STAGE 4

STAGE 1: MENU NAVIGATION
1. Create the main menu, CRUD menu and top ten menu.
2. Implement navigation between menus.
3. Handle invalid options.
4. Display "Not implemented!" for unfinished operations.

STAGE 2: DATABASE INITIALIZATION
1. Read data from companies.csv and financial.csv.
2. Replace empty values with None.
3. Create an SQLite database (investor.db).
4. Create the companies and financial tables.
5. Insert both datasets into the corresponding tables.
6. Display "Database created successfully!" and terminate.

STAGE 3: CRUD OPERATIONS
1. Display a welcome message.
2. Connect to the existing SQLite database.
3. Create companies and their corresponding financial records.
4. Search for companies by full or partial name.
5. Display matching companies with their list indexes.
6. Calculate and display financial indicators.
7. Update the financial data of selected companies.
8. Delete companies and their corresponding financial records.
9. List all companies ordered by ticker.
10. Return to the main menu after each CRUD operation.
11. Display "Not implemented!" for valid top ten menu options.
12. Terminate the program with a farewell message.
"""

import csv
from sqlalchemy import Column, String, Float, create_engine, select
from sqlalchemy.orm import declarative_base, Session



# DATABASE CONFIGURATION


# Create the declarative base for ORM models
Base = declarative_base()

# Configure the database engine
engine = create_engine("sqlite:///investor.db")


# ORM MODELS

class Companies(Base):
    """Represent company identification and industry information."""

    __tablename__ = "companies"

    ticker = Column(String, primary_key=True)
    name = Column(String)
    sector = Column(String)


class Financial(Base):
    """Represent financial data associated with a company ticker."""

    __tablename__ = "financial"

    ticker = Column(String, primary_key=True)
    ebitda = Column(Float)
    sales = Column(Float)
    net_profit = Column(Float)
    market_price = Column(Float)
    net_debt = Column(Float)
    assets = Column(Float)
    equity = Column(Float)
    cash_equivalents = Column(Float)
    liabilities = Column(Float)


# STAGE 2: DATABASE INITIALIZATION


def read_csv(file_path):
    """Read CSV data, replace empty values with None,
    and return the header and cleaned rows.
    """

    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)

        # Extract column names
        header = next(reader)

        # Replace empty values with None
        rows = []

        for row in reader:
            cleaned_row = [
                None if value == "" else value for value in row
            ]
            rows.append(cleaned_row)

    return header, rows


def create_tables(engine):
    """Create all missing database tables defined in Base."""

    Base.metadata.create_all(engine)


def insert_data(session, model, headers, rows):
    """Convert CSV rows into ORM objects and add them to the session."""

    for row in rows:

        # Map column names to their corresponding values
        data = dict(zip(headers, row))

        # Unpack the dictionary into ORM model arguments
        record = model(**data)

        # Register the object for insertion
        session.add(record)


def initialize_database():
    """Create and populate the SQLite database from CSV files."""

    # Read and clean CSV files
    companies_header, companies_rows = read_csv("companies.csv")
    financial_header, financial_rows = read_csv("financial.csv")

    # Create database tables
    create_tables(engine)

    # Open database session
    with Session(engine) as session:

        # Register company records for insertion
        insert_data(
            session,
            Companies,
            companies_header,
            companies_rows
        )

        # Register financial records for insertion
        insert_data(
            session,
            Financial,
            financial_header,
            financial_rows
        )

        # Persist both datasets in a single transaction
        session.commit()

    print("Database created successfully!")



# STAGE 3: HELPER FUNCTIONS


def calculate_ratio(numerator, denominator):
    """Calculate a financial ratio and round it to two decimal places.

    Return None if either value is missing or the denominator is zero.
    """

    if numerator is None or denominator is None or denominator == 0:
        return None
    else:
        result = round(numerator / denominator, 2)
        return result



# STAGE 3: CRUD OPERATIONS


def create_company():
    """Create a company and its corresponding financial record."""

    # Collect company information
    ticker_input = input("Enter ticker (in the format 'MOON'):\n")
    company_input = input("Enter company (in the format 'Moon Corp'):\n")
    industries_input = input("Enter industries (in the format 'Technology'):\n")

    # Collect financial values
    ebitda_input = float(input("Enter ebitda (in the format '987654321'):\n"))
    sales_input = float(input("Enter sales (in the format '987654321'):\n"))
    profit_input = float(input("Enter net profit (in the format '987654321'):\n"))
    market_price_input = float(input("Enter market price (in the format '987654321'):\n"))
    net_debt_input = float(input("Enter net debt (in the format '987654321'):\n"))
    assets_input = float(input("Enter assets (in the format '987654321'):\n"))
    equity_input = float(input("Enter equity (in the format '987654321'):\n"))
    cash_input = float(input("Enter cash equivalents (in the format '987654321'):\n"))
    liabilities_input = float(input("Enter liabilities (in the format '987654321'):\n"))

    with Session(engine) as session:

        # Create company ORM object
        new_company = Companies(
            ticker=ticker_input,
            name=company_input,
            sector=industries_input
        )

        # Create financial ORM object using the same ticker
        new_financial_model = Financial(
            ticker=ticker_input,
            ebitda=ebitda_input,
            sales=sales_input,
            net_profit=profit_input,
            market_price=market_price_input,
            net_debt=net_debt_input,
            assets=assets_input,
            equity=equity_input,
            cash_equivalents=cash_input,
            liabilities=liabilities_input
        )

        # Register both objects for insertion
        session.add_all([new_company, new_financial_model])

        # Commit both records in a single transaction
        session.commit()

    print("Company created successfully!")


def read_company():
    """Search for a company and display its financial indicators."""

    # Ask for a full or partial company name
    company_name = input("Enter company name:\n")

    with Session(engine) as session:

        # Search for matching companies
        statement = select(Companies).where(
            Companies.name.ilike(f"%{company_name}%")
        )

        companies = session.scalars(statement).all()

        # Check whether matching companies exist
        if not companies:
            print("Company not found!")
            return

        # List matching companies with their indexes
        for index, company in enumerate(companies):
            print(index, company.name)

        # Select a company by its list index
        number = int(input("Enter company number:\n"))
        selected_company = companies[number]

        # Retrieve the corresponding financial record
        statement = select(Financial).where(
            Financial.ticker == selected_company.ticker
        )

        financial = session.scalars(statement).first()

        # Calculate financial indicators
        pe = calculate_ratio(
            financial.market_price, financial.net_profit
        )
        ps = calculate_ratio(
            financial.market_price, financial.sales
        )
        pb = calculate_ratio(
            financial.market_price, financial.assets
        )
        nd_ebitda = calculate_ratio(
            financial.net_debt, financial.ebitda
        )
        roe = calculate_ratio(
            financial.net_profit, financial.equity
        )
        roa = calculate_ratio(
            financial.net_profit, financial.assets
        )
        la = calculate_ratio(
            financial.liabilities, financial.assets
        )

        # Display company information
        print(selected_company.ticker, selected_company.name)

        # Display financial indicators
        print(f"P/E = {pe}")
        print(f"P/S = {ps}")
        print(f"P/B = {pb}")
        print(f"ND/EBITDA = {nd_ebitda}")
        print(f"ROE = {roe}")
        print(f"ROA = {roa}")
        print(f"L/A = {la}")



def update_company():
    """Update the financial data of a selected company."""

    # Ask for a full or partial company name
    company_name = input("Enter company name:\n")

    with Session(engine) as session:

        # Search for matching companies
        statement = select(Companies).where(
            Companies.name.ilike(f"%{company_name}%")
        )

        companies = session.scalars(statement).all()

        # Check whether matching companies exist
        if not companies:
            print("Company not found!")
            return

        # List matching companies with their indexes
        for index, company in enumerate(companies):
            print(index, company.name)

        # Select a company by its list index
        number = int(input("Enter company number:\n"))
        selected_company = companies[number]

        # Retrieve the corresponding financial record
        statement = select(Financial).where(
            Financial.ticker == selected_company.ticker
        )

        financial = session.scalars(statement).first()

        # Collect new financial values
        ebitda_input = float(input("Enter ebitda (in the format '987654321'):\n"))
        sales_input = float(input("Enter sales (in the format '987654321'):\n"))
        profit_input = float(input("Enter net profit (in the format '987654321'):\n"))
        market_price_input = float(input("Enter market price (in the format '987654321'):\n"))
        net_debt_input = float(input("Enter net debt (in the format '987654321'):\n"))
        assets_input = float(input("Enter assets (in the format '987654321'):\n"))
        equity_input = float(input("Enter equity (in the format '987654321'):\n"))
        cash_input = float(input("Enter cash equivalents (in the format '987654321'):\n"))
        liabilities_input = float(input("Enter liabilities (in the format '987654321'):\n"))

        # Modify the attributes of the existing financial object
        financial.ebitda = ebitda_input
        financial.sales = sales_input
        financial.net_profit = profit_input
        financial.market_price = market_price_input
        financial.net_debt = net_debt_input
        financial.assets = assets_input
        financial.equity = equity_input
        financial.cash_equivalents = cash_input
        financial.liabilities = liabilities_input

        # Persist the updated financial values
        session.commit()

    print("Company updated successfully!")


def delete_company():
    """Delete a company and its corresponding financial record."""

    # Ask for a full or partial company name
    company_name = input("Enter company name:\n")

    with Session(engine) as session:

        # Search for matching companies
        statement = select(Companies).where(
            Companies.name.ilike(f"%{company_name}%")
        )

        companies = session.scalars(statement).all()

        # Check whether matching companies exist
        if not companies:
            print("Company not found!")
            return

        # List matching companies with their indexes
        for index, company in enumerate(companies):
            print(index, company.name)

        # Select a company by its list index
        number = int(input("Enter company number:\n"))
        selected_company = companies[number]

        # Retrieve the corresponding financial record
        statement = select(Financial).where(
            Financial.ticker == selected_company.ticker
        )

        financial = session.scalars(statement).first()

        # Delete the financial record if it exists
        if financial is not None:
            session.delete(financial)

        # Delete the company record
        session.delete(selected_company)

        # Commit both deletions in a single transaction
        session.commit()

    print("Company deleted successfully!")


def list_companies():
    """Display the ticker, name and sector of all companies,
    ordered by ticker.
    """

    with Session(engine) as session:

        # Retrieve all companies ordered by ticker
        statement = select(Companies).order_by(Companies.ticker)
        companies = session.scalars(statement).all()

        # Display company list
        print("COMPANY LIST")

        for company in companies:
            print(company.ticker, company.name, company.sector)


# STAGE 1: MENU FUNCTIONS


def main_menu():
    """Display the main menu."""

    print(
        "MAIN MENU\n"
        "0 Exit\n"
        "1 CRUD operations\n"
        "2 Show top ten companies by criteria"
    )


def crud_menu():
    """Display the available CRUD operations."""

    print(
        "CRUD MENU\n"
        "0 Back\n"
        "1 Create a company\n"
        "2 Read a company\n"
        "3 Update a company\n"
        "4 Delete a company\n"
        "5 List all companies"
    )


def top_ten_menu():
    """Display the available company ranking criteria."""

    print(
        "TOP TEN MENU\n"
        "0 Back\n"
        "1 List by ND/EBITDA\n"
        "2 List by ROE\n"
        "3 List by ROA"
    )


def get_choice():
    """Return the user's menu choice as an integer,
    or -1 if the input cannot be converted to an integer.
    """

    print()
    print("Enter an option:")

    try:
        return int(input())
    except ValueError:
        return -1



# MAIN CONTROLLER: STAGES 1 AND 3


def main():
    """Manage menu navigation, user input and CRUD operations."""

    # Display welcome message once
    print("Welcome to the Investor Program!")

    while True:

        # Display main menu
        print()
        main_menu()

        # Get user input
        print()
        print("Enter an option:")
        choice = input()

        # Handle main menu selection
        match choice:

            case "0":
                print("Have a nice day!")
                return

            case "1":

                # Display CRUD menu
                print()
                crud_menu()

                print()
                print("Enter an option:")
                sub_choice = input()

                # Handle CRUD menu selection
                match sub_choice:

                    case "0":
                        continue

                    case "1":
                        create_company()

                    case "2":
                        read_company()

                    case "3":
                        update_company()

                    case "4":
                        delete_company()

                    case "5":
                        list_companies()

                    case _:
                        print("Invalid option!")

            case "2":

                # Display top ten menu
                print()
                top_ten_menu()

                print()
                print("Enter an option:")
                sub_choice = input()

                # Handle top ten menu selection
                match sub_choice:

                    case "0":
                        continue

                    case "1" | "2" | "3":
                        print("Not implemented!")

                    case _:
                        print("Invalid option!")

            case _:
                print("Invalid option!")


# ============================================================
# PROGRAM ENTRY POINT
# ============================================================

if __name__ == "__main__":
    main()
