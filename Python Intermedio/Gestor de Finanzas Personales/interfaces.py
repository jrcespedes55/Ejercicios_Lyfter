import FreeSimpleGUI as sg
import data
import logic


FILE_PATH = "Data/transactions.csv"
CATEGORIES_FILE_PATH = "Data/categories.csv"
EXPORT_FILE_PATH = "Data/transactions_export.csv"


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


def create_table_row_colors(transactions, categories):

    row_colors = []

    for index, transaction in enumerate(transactions):

        category = categories.get(transaction.category)

        if category:
            color = category.color
        else:
            color = "#FFFFFF"

        row_colors.append((index, "black", color))

    return row_colors


def show_main_window():

    table_headings = [
        "Date",
        "Title",
        "Amount",
        "Category",
        "Transaction type"
    ]

    transactions = data.load_transactions(FILE_PATH)
    categories = data.load_categories(CATEGORIES_FILE_PATH)

    displayed_transactions = transactions

    table_data = create_table_data(displayed_transactions)

    row_colors = create_table_row_colors(
        displayed_transactions,
        categories
    )

    layout = [
        [sg.Text("Personal Finance Manager", font=("Arial", 16))],

        [
            sg.Text("Start date (DD/MM/YYYY):"),
            sg.Input(key="-START-DATE-", size=(15, 1)),

            sg.Text("End date (DD/MM/YYYY):"),
            sg.Input(key="-END-DATE-", size=(15, 1)),

            sg.Button("Filter"),
            sg.Button("Show All")
        ],

        [sg.Table(
            values=table_data,
            headings=table_headings,
            background_color="white",
            text_color="black",
            auto_size_columns=True,
            justification="center",
            num_rows=10,
            key="-TRANSACTIONS-",
            alternating_row_color="#EAEAEA",
            enable_events=True,
            select_mode=sg.TABLE_SELECT_MODE_BROWSE,
            selected_row_colors=("white", "blue"),
            row_colors=row_colors
        )],

        [
            sg.Button("Add Income"),
            sg.Button("Add Expense"),
            sg.Button("Add Category"),
            sg.Button("Edit Category")
        ],

        [
            sg.Button(
                "Delete Transaction",
                button_color=("white", "red")
            ),
            sg.Button("Exportar a CSV")
        ],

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
            categories = data.load_categories(CATEGORIES_FILE_PATH)
            displayed_transactions = transactions

            table_data = create_table_data(displayed_transactions)

            row_colors = create_table_row_colors(
                displayed_transactions,
                categories
            )

            window["-TRANSACTIONS-"].update(
                values=table_data,
                row_colors=row_colors
            )

            window["-START-DATE-"].update("")
            window["-END-DATE-"].update("")

        elif event == "Add Expense":

            show_transaction_window(False)

            transactions = data.load_transactions(FILE_PATH)
            categories = data.load_categories(CATEGORIES_FILE_PATH)
            displayed_transactions = transactions

            table_data = create_table_data(displayed_transactions)

            row_colors = create_table_row_colors(
                displayed_transactions,
                categories
            )

            window["-TRANSACTIONS-"].update(
                values=table_data,
                row_colors=row_colors
            )

            window["-START-DATE-"].update("")
            window["-END-DATE-"].update("")

        elif event == "Add Category":

            show_category_window()

            categories = data.load_categories(CATEGORIES_FILE_PATH)

            row_colors = create_table_row_colors(
                displayed_transactions,
                categories
            )

            window["-TRANSACTIONS-"].update(
                row_colors=row_colors
            )

        elif event == "Edit Category":

            show_edit_category_window()

            categories = data.load_categories(CATEGORIES_FILE_PATH)

            row_colors = create_table_row_colors(
                displayed_transactions,
                categories
            )

            window["-TRANSACTIONS-"].update(
                row_colors=row_colors
            )

        elif event == "Filter":

            try:
                start_date = values["-START-DATE-"]
                end_date = values["-END-DATE-"]

                displayed_transactions = logic.filter_transactions(
                    transactions,
                    start_date,
                    end_date
                )

                table_data = create_table_data(displayed_transactions)

                row_colors = create_table_row_colors(
                    displayed_transactions,
                    categories
                )

                window["-TRANSACTIONS-"].update(
                    values=table_data,
                    row_colors=row_colors
                )

            except ValueError as error:
                sg.popup_error(str(error))

        elif event == "Show All":

            displayed_transactions = transactions

            table_data = create_table_data(displayed_transactions)

            row_colors = create_table_row_colors(
                displayed_transactions,
                categories
            )

            window["-TRANSACTIONS-"].update(
                values=table_data,
                row_colors=row_colors
            )

            window["-START-DATE-"].update("")
            window["-END-DATE-"].update("")

        elif event == "Exportar a CSV":

            transactions = data.load_transactions(FILE_PATH)

            if not transactions:
                sg.popup_error("There are no transactions to export.")
                continue

            try:
                data.export_transactions_csv(
                    EXPORT_FILE_PATH,
                    transactions
                )

                sg.popup(
                    "CSV file exported successfully!\n\n"
                    f"Location: {EXPORT_FILE_PATH}"
                )

            except OSError as error:
                sg.popup_error(f"Error exporting CSV: {error}")

        elif event == "Delete Transaction":

            selected_rows = values["-TRANSACTIONS-"]

            if not selected_rows:
                sg.popup_error("Please select a transaction.")
                continue

            selected_index = selected_rows[0]

            confirmation = sg.popup_yes_no(
                "Are you sure you want to delete this transaction?"
            )

            if confirmation == "Yes":

                selected_transaction = displayed_transactions[selected_index]

                transactions.remove(selected_transaction)

                data.save_transactions(
                    FILE_PATH,
                    transactions
                )

                displayed_transactions = transactions

                table_data = create_table_data(displayed_transactions)

                row_colors = create_table_row_colors(
                    displayed_transactions,
                    categories
                )

                window["-TRANSACTIONS-"].update(
                    values=table_data,
                    row_colors=row_colors
                )

                window["-START-DATE-"].update("")
                window["-END-DATE-"].update("")

    window.close()


def show_category_window():

    categories = data.load_categories(CATEGORIES_FILE_PATH)

    layout = [
        [sg.Text("Add Category", font=("Arial", 16))],

        [
            sg.Text("Category", size=(12, 1)),
            sg.Input(key="-CATEGORY-", size=(25, 1))
        ],

        [
            sg.Text("Color", size=(12, 1)),
            sg.Input(
                default_text="#FFFFFF",
                key="-COLOR-",
                size=(12, 1),
                readonly=True
            ),
            sg.ColorChooserButton(
                "Choose Color",
                target="-COLOR-"
            )
        ],

        [
            sg.Push(),
            sg.Button("Save Category"),
            sg.Button("Cancel")
        ]
    ]

    window = sg.Window(
        "Add Category",
        layout,
        size=(450, 200),
        background_color="gray",
        element_padding=(8, 8),
        modal=True
    )

    while True:

        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Cancel":
            break

        elif event == "Save Category":

            try:
                logic.add_category(
                    categories,
                    values["-CATEGORY-"],
                    values["-COLOR-"]
                )

                data.save_categories(
                    CATEGORIES_FILE_PATH,
                    categories
                )

                sg.popup("Category added successfully!")

                break

            except ValueError as error:
                sg.popup_error(str(error))

    window.close()


def show_edit_category_window():

    categories = data.load_categories(CATEGORIES_FILE_PATH)

    if not categories:
        sg.popup_error("There are no categories to edit.")
        return

    category_names = list(categories.keys())

    layout = [
        [sg.Text("Edit Category Color", font=("Arial", 16))],

        [
            sg.Text("Category", size=(12, 1)),
            sg.Combo(
                values=category_names,
                key="-EDIT-CATEGORY-",
                size=(23, 1),
                readonly=True,
                enable_events=True
            )
        ],

        [
            sg.Text("Color", size=(12, 1)),
            sg.Input(
                default_text="#FFFFFF",
                key="-EDIT-COLOR-",
                size=(12, 1),
                readonly=True
            ),
            sg.ColorChooserButton(
                "Choose Color",
                target="-EDIT-COLOR-"
            )
        ],

        [
            sg.Push(),
            sg.Button("Save Changes"),
            sg.Button("Cancel")
        ]
    ]

    window = sg.Window(
        "Edit Category",
        layout,
        size=(450, 200),
        background_color="gray",
        element_padding=(8, 8),
        modal=True
    )

    while True:

        event, values = window.read()

        if event == sg.WIN_CLOSED or event == "Cancel":
            break

        elif event == "-EDIT-CATEGORY-":

            selected_category = values["-EDIT-CATEGORY-"]

            if selected_category:
                window["-EDIT-COLOR-"].update(
                    value=categories[selected_category].color
                )

        elif event == "Save Changes":

            selected_category = values["-EDIT-CATEGORY-"]
            selected_color = values["-EDIT-COLOR-"]

            if not selected_category:
                sg.popup_error("Please select a category.")
                continue

            try:
                logic.update_category_color(
                    categories,
                    selected_category,
                    selected_color
                )

                data.save_categories(
                    CATEGORIES_FILE_PATH,
                    categories
                )

                sg.popup("Category color updated successfully!")

                break

            except ValueError as error:
                sg.popup_error(str(error))

    window.close()


def show_transaction_window(is_income):

    if is_income:
        transaction_type = "income"
        window_title = "Add Income"
    else:
        transaction_type = "expense"
        window_title = "Add Expense"

    categories = data.load_categories(CATEGORIES_FILE_PATH)

    if not categories:
        sg.popup_error("Please add a category before creating a transaction.")
        return

    layout = [
        [sg.Text(window_title, font=("Arial", 16))],

        [
            sg.Text("Date", size=(12, 1)),
            sg.Input(key="-DATE-", size=(25, 1))
        ],

        [
            sg.Text("Title", size=(12, 1)),
            sg.Input(key="-TITLE-", size=(25, 1))
        ],

        [
            sg.Text("Amount", size=(12, 1)),
            sg.Input(key="-AMOUNT-", size=(25, 1))
        ],

        [
            sg.Text("Category", size=(12, 1)),
            sg.Combo(
                values=list(categories.keys()),
                key="-CATEGORY-",
                size=(23, 1),
                readonly=True
            )
        ],

        [
            sg.Push(),
            sg.Button(f"Save {transaction_type.capitalize()}"),
            sg.Button("Cancel")
        ]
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
                        transactions,
                        date,
                        title,
                        amount,
                        category
                    )
                else:
                    logic.add_expense(
                        transactions,
                        date,
                        title,
                        amount,
                        category
                    )

                data.save_transactions(
                    FILE_PATH,
                    transactions
                )

                sg.popup("Transaction added successfully!")

                break

            except ValueError as error:
                sg.popup_error(str(error))

    window.close()


def main():
    show_main_window()


if __name__ == "__main__":
    main()