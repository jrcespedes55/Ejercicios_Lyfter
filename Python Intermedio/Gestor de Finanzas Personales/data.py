
import csv
from transaction import Transaction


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
