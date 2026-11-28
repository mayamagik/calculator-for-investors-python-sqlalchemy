
"""
CALCULATOR FOR INVESTORS


STAGE 1: MENU NAVIGATION
1. Create the main menu, CRUD menu and top ten menu.
2. Implement navigation between menus.
3. Handle invalid options.
4. Display "Not implemented!" for unfinished operations.

STAGE 2: DATABASE INITIALIZATION
1. Read data from test/companies.csv and test/financial.csv.
2. Replace empty values with None.
3. Create an SQLite database (investor.db).
4. Create the companies and financial tables.
5. Insert both datasets into the corresponding tables.
6. Display "Database created successfully!" and terminate.
"""
import csv
from sqlalchemy import Column, String, Float, create_engine
from sqlalchemy.orm import declarative_base, Session


# STAGE 2: DATABASE INITIALIZATION

# Define Base once, outside the functions
Base = declarative_base()


# Define Companies and Financial models
class Companies(Base):
    __tablename__ = "companies"
    ticker = Column(String, primary_key=True)
    name = Column(String)
    sector = Column(String)

class Financial(Base):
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


# Read and clean CSV data
def read_csv(file_path):
    with open(file_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.reader(file)

        header = next(reader)

        rows = []
        for row in reader:
            cleaned_row = [None if value == "" else value for value in row]
            rows.append(cleaned_row)

    return header, rows

# Create SQLite tables using SQLAlchemy
def create_tables(engine):
    Base.metadata.create_all(engine)

# Insert CSV values in database
def insert_data(session, model, headers, rows):
    for row in rows:
        data = dict(zip(headers, row))
        record = model(**data)
        session.add(record)

# Initialize database
def initialize_database():
    # Read CSV files
    companies_header, companies_rows = read_csv("companies.csv")
    financial_header, financial_rows = read_csv("financial.csv")

    # Create database engine
    engine = create_engine("sqlite:///investor.db")

    # Create database tables
    create_tables(engine)

    # Open database session
    with Session(engine) as session:
        insert_data(session, Companies,
                    companies_header, companies_rows)

        insert_data(session, Financial,
                    financial_header, financial_rows)

        session.commit()

    print("Database created successfully!")



# STAGE 1: MENUS

def main_menu():
    print("MAIN MENU\n0 Exit\n1 CRUD operations\n2 Show top ten companies by criteria")

def crud_menu():
    print("CRUD MENU\n0 Back\n1 Create a company\n2 Read a company\n3 Update a company\n4 Delete a company\n5 List all companies")

def top_ten_menu():
    print("TOP TEN MENU\n0 Back\n1 List by ND/EBITDA\n2 List by ROE\n3 List by ROA")

def get_choice():
    print()
    print("Enter an option:")
    try:
        return int(input())
    except ValueError:
        return -1

def main():
    while True:
        # 1. Display main menu
        main_menu()

        # 2. Get user input
        print()
        print("Enter an option:")
        choice = input()

        # 3. Handle main menu selection
        match choice:
            case "0":
                print()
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
                    case "1" | "2" | "3" | "4" | "5":
                        print("Not implemented!")
                        print()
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


if __name__ == "__main__":
    initialize_database()

