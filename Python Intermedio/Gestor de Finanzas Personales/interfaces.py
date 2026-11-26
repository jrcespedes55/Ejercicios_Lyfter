import FreeSimpleGUI as sg
import data
import logic

FILE_PATH = "Data/transactions.csv"

def show_main_window():

    table_headings = [
        "Date",
        "Title",
        "Amount",
        "Category",
        "Transaction type"
    ]

    transactions = data.load_transactions(FILE_PATH)

    table_data = []

    for transaction in transactions:
        table_data.append([
            transaction.date,
            transaction.title,
            f"{transaction.amount:,.0f}",
            transaction.category,
            transaction.transaction_type
        ])

    layout = [
        [sg.Text("Personal Finance Manager", font=("Arial", 16))],

        [sg.Table(
            values=table_data,
            headings=table_headings,
            background_color="white",
            text_color="black",
            auto_size_columns=True,
            justification="center",
            num_rows=10,
            key="-TRANSACTIONS-",
            alternating_row_color="#EAEAEA"
        )],

        [sg.Button("Add Income"), sg.Button("Add Expense")],

        [sg.Button("Exit")]
    ]

    window = sg.Window(
        "Personal Finance Manager",
        layout,
        background_color="gray"
    )

    while True:

        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Exit":
            break

        elif event == "Add Income":
            show_transaction_window(True)
            transactions = data.load_transactions(FILE_PATH)
            table_data = create_table_data(transactions)
            window["-TRANSACTIONS-"].update(values=table_data)

        elif event == "Add Expense":
            show_transaction_window(False)
            transactions = data.load_transactions(FILE_PATH)
            table_data = create_table_data(transactions)
            window["-TRANSACTIONS-"].update(values=table_data)

    window.close()


def create_table_data(transactions):

    table_data = []

    for transaction in transactions:
        table_data.append([
            transaction.date,
            transaction.title,
            f"{transaction.amount:,.0f}",
            transaction.category,
            transaction.transaction_type
        ])

    return table_data


def show_transaction_window(is_income):

    if is_income:
        transaction_type = "income"
        window_title = "Add Income"
    else:
        transaction_type = "expense"
        window_title = "Add Expense"

    layout = [
        [sg.Text(window_title, font=("Arial", 16))],

        [sg.Text("Date", size=(12, 1)),
         sg.Input(key="-DATE-", size=(25, 1))],

        [sg.Text("Title", size=(12, 1)),
         sg.Input(key="-TITLE-", size=(25, 1))],

        [sg.Text("Amount", size=(12, 1)),
         sg.Input(key="-AMOUNT-", size=(25, 1))],

        [sg.Text("Category", size=(12, 1)),
         sg.Combo(
    values=categories,
    key="-CATEGORY-",
    size=(23, 1),
    readonly=True
),

        [sg.Push(),
        sg.Button(f"Save {transaction_type.capitalize()}"),
         sg.Button("Cancel")]
    ]

    window = sg.Window(
        window_title,
        layout,
        size=(400, 270),
        background_color="gray",
        element_padding=(8, 8),
        modal=True
    )

    while True:

        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Cancel":
            break

        elif event == f"Save {transaction_type.capitalize()}":

            try:
                date = logic.validate_date(values["-DATE-"])
                title = logic.validate_title(values["-TITLE-"])
                amount = logic.validate_amount(values["-AMOUNT-"])
                category = logic.validate_category(values["-CATEGORY-"])

                transactions = data.load_transactions(FILE_PATH)

                if is_income:
                    logic.add_income(
                        transactions, date, title, amount, category
                    )
                else:
                    logic.add_expense(
                        transactions, date, title, amount, category
                    )

                data.save_transactions(FILE_PATH, transactions)

                sg.popup("Transaction added successfully!")

                break

            except ValueError as error:
                sg.popup_error(str(error))

    window.close()


def main():
    show_main_window()


if __name__ == "__main__":
    main()
