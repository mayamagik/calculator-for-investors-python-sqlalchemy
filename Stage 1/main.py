
"""
CALCULATOR FOR INVESTORS

STAGE 1:
1. Create MAIN MENU, CRUD MENU, TOP TEN MENU.
2. Implement navigation between menus.
3. Handle invalid options.
4. Display "Not implemented!" for unfinished operations.
"""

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
    main()

