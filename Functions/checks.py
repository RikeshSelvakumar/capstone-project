import math
from datetime import date, datetime

from Data.categories import INCOME_CATEGORIES, EXPENSE_CATEGORIES


def check_amount(entered):
    cleaned = entered.strip().removeprefix("£").replace(",", "")
    try:
        amount = float(cleaned)
    except ValueError:
        return None, "Enter the amount as a number, such as 12.50"
    if not math.isfinite(amount):
        return None, "Enter the amount as a number, such as 12.50"
    pence = round(amount * 100)
    if pence <= 0:
        return None, "The amount has to be more than zero"
    return pence, None


def check_description(entered):
    cleaned = entered.strip()
    if len(cleaned) > 50:
        return None, "Keep the description to 50 characters or fewer"
    return cleaned, None

def check_date(entered):
    if entered > date.today():
        return None, "The date can't be in the future"
    return entered.isoformat(), None

def check_category(transaction_type, entered):
    if transaction_type == "+":
        categories = INCOME_CATEGORIES
    else:
        categories = EXPENSE_CATEGORIES

    if entered not in categories:
        return None, "Choose a category from the list"
    return entered, None