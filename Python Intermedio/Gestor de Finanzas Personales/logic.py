from transaction import Transaction
from category import Category
from datetime import datetime


def validate_date(date):

    try:
        parsed_date = datetime.strptime(date, "%Y-%m-%d")
    except (ValueError, TypeError):
        raise ValueError("Invalid date. Use YYYY-MM-DD.")

    if parsed_date.strftime("%Y-%m-%d") != date:
        raise ValueError("Invalid date. Use YYYY-MM-DD.")

    if parsed_date.date() > datetime.today().date():
        raise ValueError("Date cannot be in the future.")

    return date


def validate_title(title):

    if not isinstance(title, str) or not title.strip():
        raise ValueError("Title cannot be empty.")

    return title.strip()


def validate_category(category):

    if not isinstance(category, str) or not category.strip():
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


def validate_color(color):

    if not isinstance(color, str):
        raise ValueError("Invalid color. Use hexadecimal format.")

    if len(color) != 7 or not color.startswith("#"):
        raise ValueError("Invalid color. Use hexadecimal format.")

    try:
        int(color[1:], 16)
    except ValueError:
        raise ValueError("Invalid color. Use hexadecimal format.")

    return color.upper()


def add_income(transactions, date, title, amount, category):

    date = validate_date(date)
    title = validate_title(title)
    amount = validate_amount(amount)
    category = validate_category(category)

    new_income = Transaction(
        date, title, amount, category, "Income"
    )

    transactions.append(new_income)

    return new_income


def add_expense(transactions, date, title, amount, category):

    date = validate_date(date)
    title = validate_title(title)
    amount = validate_amount(amount)
    category = validate_category(category)

    new_expense = Transaction(
        date, title, amount, category, "Expense"
    )

    transactions.append(new_expense)

    return new_expense


def add_category(categories, category, color):

    category = validate_category(category)
    color = validate_color(color)

    for existing_category in categories:

        if existing_category.lower() == category.lower():
            raise ValueError("This category already exists.")

    new_category = Category(category, color)
    categories[category] = new_category

    return category


def update_category_color(categories, category, color):

    if category not in categories:
        raise ValueError("Category does not exist.")

    color = validate_color(color)

    categories[category].update_color(color)

    return category


def validate_filter_date(date):

    try:
        parsed_date = datetime.strptime(date, "%d/%m/%Y")
    except (ValueError, TypeError):
        raise ValueError("Invalid date. Use DD/MM/YYYY.")

    if parsed_date.strftime("%d/%m/%Y") != date:
        raise ValueError("Invalid date. Use DD/MM/YYYY.")

    return parsed_date


def filter_transactions(transactions, start_date, end_date):

    start_date = validate_filter_date(start_date)
    end_date = validate_filter_date(end_date)

    if start_date > end_date:
        raise ValueError("Start date cannot be after end date.")

    filtered_transactions = []

    for transaction in transactions:

        try:
            transaction_date = datetime.strptime(
                transaction.date,
                "%Y-%m-%d"
            )
        except (ValueError, TypeError):

            try:
                transaction_date = datetime.strptime(
                    transaction.date,
                    "%d/%m/%Y"
                )
            except (ValueError, TypeError):
                continue

        if start_date <= transaction_date <= end_date:
            filtered_transactions.append(transaction)

    return filtered_transactions