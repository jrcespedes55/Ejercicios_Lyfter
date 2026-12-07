import csv
from transaction import Transaction
from category import Category


def save_transactions(filename, transactions):

    with open(filename, "w", newline="", encoding="utf-8") as file:

        fieldnames = [
            "date",
            "title",
            "amount",
            "category",
            "transaction_type"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()

        for transaction in transactions:

            writer.writerow({
                "date": transaction.date,
                "title": transaction.title,
                "amount": transaction.amount,
                "category": transaction.category,
                "transaction_type": transaction.transaction_type
            })


def load_transactions(filename):

    transactions = []

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                transaction = Transaction(
                    row["date"],
                    row["title"],
                    float(row["amount"]),
                    row["category"],
                    row["transaction_type"]
                )

                transactions.append(transaction)

    except FileNotFoundError:
        return transactions

    return transactions


def save_categories(filename, categories):

    with open(filename, "w", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)
        writer.writerow(["category", "color"])

        for category_name, category in categories.items():
            writer.writerow([category_name, category.color])


def load_categories(filename):

    categories = {}

    try:
        with open(filename, "r", newline="", encoding="utf-8") as file:

            reader = csv.DictReader(file)

            for row in reader:

                category_name = row["category"]
                color = row.get("color", "")

                if not color:
                    color = "#FFFFFF"

                categories[category_name] = Category(
                    category_name,
                    color
                )

    except FileNotFoundError:
        return categories

    return categories


def export_transactions_csv(filename, transactions):

    total_income = 0
    total_expenses = 0

    with open(filename, "w", newline="", encoding="utf-8-sig") as file:

        writer = csv.writer(file)

        writer.writerow([
            "Date",
            "Title",
            "Amount",
            "Category",
            "Type"
        ])

        for transaction in transactions:

            if transaction.transaction_type.lower() == "income":
                amount = transaction.amount
                total_income += transaction.amount
                transaction_type = "Income"

            else:
                amount = -transaction.amount
                total_expenses += transaction.amount
                transaction_type = "Expense"

            writer.writerow([
                transaction.date,
                transaction.title,
                amount,
                transaction.category,
                transaction_type
            ])

        net_balance = total_income - total_expenses

        writer.writerow([])
        writer.writerow(["Totals:"])
        writer.writerow(["Income:", f"₡{total_income:,.0f}"])
        writer.writerow(["Expenses:", f"₡{total_expenses:,.0f}"])
        writer.writerow(["Net Balance:", f"₡{net_balance:,.0f}"])