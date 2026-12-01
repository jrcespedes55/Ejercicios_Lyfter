import logic
import data

# This is no longer used but this is how I started building it

FILE_PATH = "Data/transactions.csv"


def get_valid_input(prompt, validation_function):

    while True:

        value = input(prompt)

        try:
            return validation_function(value)

        except ValueError as error:
            print(f"Error: {error}")


def main():

    transactions = data.load_transactions(FILE_PATH)

    while True:

        print("\n--- PERSONAL FINANCE MANAGER ---")
        print("1. Add income")
        print("2. Add expense")
        print("3. Show transactions")
        print("4. Exit")

        option = input("Select an option: ")

        if option == "1" or option == "2":

            date = get_valid_input(
                "Date (YYYY-MM-DD): ",
                logic.validate_date
            )

            title = get_valid_input(
                "Title: ",
                logic.validate_title
            )

            category = get_valid_input(
                "Category: ",
                logic.validate_category
            )

            amount = get_valid_input(
                "Amount: ",
                logic.validate_amount
            )

            if option == "1":
                logic.add_income(
                    transactions, date, title, amount, category
                )
            else:
                logic.add_expense(
                    transactions, date, title, amount, category
                )

            data.save_transactions(FILE_PATH, transactions)

            print("Transaction added successfully!")

        elif option == "3":

            if not transactions:
                print("No transactions registered.")

            else:
                for transaction in transactions:

                    print(
                        f"{transaction.date} | "
                        f"{transaction.title} | "
                        f"{transaction.amount} | "
                        f"{transaction.category} | "
                        f"{transaction.transaction_type}"
                    )

        elif option == "4":

            print("Goodbye!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
