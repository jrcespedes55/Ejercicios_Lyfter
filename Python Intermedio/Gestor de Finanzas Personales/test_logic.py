import pytest
from datetime import datetime, timedelta

import logic
from transaction import Transaction


# --------------------------------
# Date validation tests
# --------------------------------

def test_validate_date_accepts_today():

    today = datetime.today().strftime("%Y-%m-%d")

    result = logic.validate_date(today)

    assert result == today


def test_validate_date_rejects_future_date():

    tomorrow = (
        datetime.today() + timedelta(days=1)
    ).strftime("%Y-%m-%d")

    with pytest.raises(ValueError):
        logic.validate_date(tomorrow)


def test_validate_date_rejects_invalid_calendar_date():

    with pytest.raises(ValueError):
        logic.validate_date("2026-02-30")


def test_validate_date_rejects_wrong_format():

    with pytest.raises(ValueError):
        logic.validate_date("03/07/2025")


# --------------------------------
# Title validation tests
# --------------------------------

def test_validate_title_accepts_valid_title():

    result = logic.validate_title("  Groceries  ")

    assert result == "Groceries"


def test_validate_title_rejects_empty_title():

    with pytest.raises(ValueError):
        logic.validate_title("   ")


# --------------------------------
# Amount validation tests
# --------------------------------

def test_validate_amount_accepts_valid_amount():

    result = logic.validate_amount("1500")

    assert result == 1500.0


def test_validate_amount_rejects_text():

    with pytest.raises(ValueError):
        logic.validate_amount("abc")


def test_validate_amount_rejects_zero():

    with pytest.raises(ValueError):
        logic.validate_amount("0")


def test_validate_amount_rejects_negative_amount():

    with pytest.raises(ValueError):
        logic.validate_amount("-500")


# --------------------------------
# Transaction creation tests
# --------------------------------

def test_add_income_creates_transaction():

    transactions = []
    today = datetime.today().strftime("%Y-%m-%d")

    result = logic.add_income(
        transactions,
        today,
        "Monthly Salary",
        800000,
        "Salary"
    )

    assert len(transactions) == 1
    assert result.transaction_type == "Income"
    assert result.amount == 800000
    assert result.category == "Salary"


def test_add_expense_creates_transaction():

    transactions = []
    today = datetime.today().strftime("%Y-%m-%d")

    result = logic.add_expense(
        transactions,
        today,
        "Groceries",
        25000,
        "Food"
    )

    assert len(transactions) == 1
    assert result.transaction_type == "Expense"
    assert result.amount == 25000
    assert result.category == "Food"


# --------------------------------
# Category tests
# --------------------------------

def test_add_category_creates_category():

    categories = {}

    result = logic.add_category(
        categories,
        "Food",
        "#FFA500"
    )

    assert result == "Food"
    assert categories["Food"] == "#FFA500"


def test_add_category_rejects_duplicate():

    categories = {
        "Food": "#FFA500"
    }

    with pytest.raises(ValueError):
        logic.add_category(
            categories,
            "food",
            "#FF0000"
        )


def test_add_category_rejects_invalid_color():

    categories = {}

    with pytest.raises(ValueError):
        logic.add_category(
            categories,
            "Food",
            "Orange"
        )


def test_update_category_color_changes_color():

    categories = {
        "Food": "#FFA500"
    }

    result = logic.update_category_color(
        categories,
        "Food",
        "#0000FF"
    )

    assert result == "Food"
    assert categories["Food"] == "#0000FF"


def test_update_category_color_rejects_missing_category():

    categories = {}

    with pytest.raises(ValueError):
        logic.update_category_color(
            categories,
            "Food",
            "#FFA500"
        )


# --------------------------------
# Transaction filter tests
# --------------------------------

def test_filter_transactions_returns_transactions_in_date_range():

    transactions = [
        Transaction(
            "2025-07-01",
            "Groceries",
            10000,
            "Food",
            "Expense"
        ),
        Transaction(
            "2025-07-15",
            "Salary",
            800000,
            "Salary",
            "Income"
        ),
        Transaction(
            "2025-08-01",
            "Electricity",
            15000,
            "Bills",
            "Expense"
        )
    ]

    result = logic.filter_transactions(
        transactions,
        "01/07/2025",
        "31/07/2025"
    )

    assert len(result) == 2
    assert result[0].title == "Groceries"
    assert result[1].title == "Salary"


def test_filter_transactions_rejects_invalid_date_range():

    transactions = []

    with pytest.raises(ValueError):
        logic.filter_transactions(
            transactions,
            "31/07/2025",
            "01/07/2025"
        )
