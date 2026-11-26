
from transaction import Transaction
from datetime import datetime


def validate_date(date):

    try:
        datetime.strptime(date, "%Y-%m-%d")
        return date
    except ValueError:
        raise ValueError("Invalid date. Use YYYY-MM-DD.")


def validate_title(title):

    if not title.strip():
        raise ValueError("Title cannot be empty.")

    return title.strip()


def validate_category(category):

    if not category.strip():
        raise ValueError("Category cannot be empty.")

    return category.strip()


def validate_amount(amount):

    try:
        amount = float(amount)
    except (ValueError, TypeError):
        raise ValueError("Amount must be a valid number.")

    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    return amount


def add_income(transactions, date, title, amount, category):

    new_income = Transaction(
        date, title, amount, category, "Income"
    )

    transactions.append(new_income)

    return new_income


def add_expense(transactions, date, title, amount, category):

    new_expense = Transaction(
        date, title, amount, category, "Expense"
    )

    transactions.append(new_expense)

    return new_expense
