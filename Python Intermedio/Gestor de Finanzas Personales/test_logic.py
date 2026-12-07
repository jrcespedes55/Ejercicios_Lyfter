import pytest
from datetime import datetime, timedelta

import logic
from transaction import Transaction
from category import Category


# Date validation tests

def test_validate_date_accepts_today():
    today = datetime.today().strftime("%Y-%m-%d")
    assert logic.validate_date(today) == today


def test_validate_date_rejects_future_date():
    future_date = (datetime.today() + timedelta(days=1)).strftime("%Y-%m-%d")

    with pytest.raises(ValueError):
        logic.validate_date(future_date)


def test_validate_date_rejects_invalid_calendar_date():
    with pytest.raises(ValueError):
        logic.validate_date("2026-02-30")


def test_validate_date_rejects_wrong_format():
    with pytest.raises(ValueError):
        logic.validate_date("07/12/2026")


# Title validation tests

def test_validate_title_accepts_valid_title():
    assert logic.validate_title("  Monthly Salary  ") == "Monthly Salary"


def test_validate_title_rejects_empty_title():
    with pytest.raises(ValueError):
        logic.validate_title("   ")


# Amount validation tests

def test_validate_amount_accepts_valid_amount():
    assert logic.validate_amount("1250") == 1250.0


def test_validate_amount_rejects_text():
    with pytest.raises(ValueError):
        logic.validate_amount("abc")


def test_validate_amount_rejects_zero():
    with pytest.raises(ValueError):
        logic.validate_amount(0)


def test_validate_amount_rejects_negative_amount():
    with pytest.raises(ValueError):
        logic.validate_amount(-10)


# Transaction tests

def test_add_income_creates_income_transaction():
    transactions = []
    today = datetime.today().strftime("%Y-%m-%d")

    result = logic.add_income(
        transactions,
        today,
        "Salary",
        800000,
        "Work"
    )

    assert isinstance(result, Transaction)
    assert result.transaction_type == "Income"
    assert result.amount == 800000
    assert len(transactions) == 1


def test_add_expense_creates_expense_transaction():
    transactions = []
    today = datetime.today().strftime("%Y-%m-%d")

    result = logic.add_expense(
        transactions,
        today,
        "Groceries",
        25000,
        "Food"
    )

    assert isinstance(result, Transaction)
    assert result.transaction_type == "Expense"
    assert result.amount == 25000
    assert len(transactions) == 1


# Category tests

def test_category_class_stores_name_and_color():
    category = Category("Food", "#FFA500")

    assert category.name == "Food"
    assert category.color == "#FFA500"


def test_category_class_updates_color():
    category = Category("Food", "#FFA500")
    category.update_color("#0000FF")

    assert category.color == "#0000FF"


def test_add_category_creates_category_object():
    categories = {}

    result = logic.add_category(categories, "Food", "#FFA500")

    assert result == "Food"
    assert isinstance(categories["Food"], Category)
    assert categories["Food"].name == "Food"
    assert categories["Food"].color == "#FFA500"


def test_add_category_rejects_duplicate():
    categories = {
        "Food": Category("Food", "#FFA500")
    }

    with pytest.raises(ValueError):
        logic.add_category(categories, "food", "#FF0000")


def test_add_category_rejects_invalid_color():
    categories = {}

    with pytest.raises(ValueError):
        logic.add_category(categories, "Food", "Orange")


def test_update_category_color_changes_color():
    categories = {
        "Food": Category("Food", "#FFA500")
    }

    result = logic.update_category_color(
        categories,
        "Food",
        "#0000FF"
    )

    assert result == "Food"
    assert categories["Food"].color == "#0000FF"


def test_update_category_color_rejects_missing_category():
    categories = {}

    with pytest.raises(ValueError):
        logic.update_category_color(categories, "Food", "#FFA500")


# Filter tests

def test_filter_transactions_returns_transactions_in_date_range():
    transactions = [
        Transaction("2026-07-01", "Rent", 200000, "Home", "Expense"),
        Transaction("2026-07-15", "Salary", 800000, "Work", "Income"),
        Transaction("2026-08-01", "Groceries", 30000, "Food", "Expense")
    ]

    result = logic.filter_transactions(
        transactions,
        "01/07/2026",
        "31/07/2026"
    )

    assert len(result) == 2
    assert result[0].title == "Rent"
    assert result[1].title == "Salary"


def test_filter_transactions_rejects_invalid_date_range():
    transactions = []

    with pytest.raises(ValueError):
        logic.filter_transactions(
            transactions,
            "31/07/2026",
            "01/07/2026"
        )