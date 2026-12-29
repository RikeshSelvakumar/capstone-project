from datetime import date, timedelta

import pytest

from Functions.checks import check_amount, check_category, check_date, check_description


@pytest.mark.parametrize("entered, pence", [("12.50", 1250), ("£1,200", 120000), (" 0.01 ", 1)])
def test_good_amounts(entered, pence):
    assert check_amount(entered) == (pence, None)


@pytest.mark.parametrize("entered", ["", "abc", "0", "-5", "nan", "inf"])
def test_bad_amounts(entered):
    value, error = check_amount(entered)
    assert value is None
    assert error


def test_description_length():
    assert check_description("a" * 50) == ("a" * 50, None)
    assert check_description("a" * 51)[0] is None


def test_dates():
    today = date.today()
    assert check_date(today) == (today.isoformat(), None)
    assert check_date(today + timedelta(days=1))[0] is None


def test_category():
    assert check_category("-", "Groceries") == ("Groceries", None)
    assert check_category("+", "Groceries")[0] is None