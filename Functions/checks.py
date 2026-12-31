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

def check_inputs(transaction_type, category, amount, description, entered_date):
    clean_category, category_error = check_category(transaction_type, category)
    clean_amount, amount_error = check_amount(amount)
    clean_description, description_error = check_description(description)
    clean_date, date_error = check_date(entered_date)
    error_list = [description_error, amount_error, category_error, date_error]
    errors = []
    for error in error_list:
        if error:
            errors.append(error)
    return errors, clean_category,clean_amount,clean_description,clean_date