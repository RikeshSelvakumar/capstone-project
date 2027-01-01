from Data.categories import CATEGORY_KEYWORDS, EXPENSE_CATEGORIES, INCOME_CATEGORIES

def shop_name(description):
    words = []
    for word in description.upper().replace(","," ").split():
        is_num = any(character.isdigit() for character in word)
        if len(word) > 2 and not is_num:
            words.append(word)
    return " ".join(words)

def learn_categories(transactions):
    learned = {}
    for transaction in transactions:
        shop = shop_name(transaction["description"])
        key = (transaction["transaction_type"], shop)
        if shop and transaction["category"] != "Uncategorised" and key not in learned:
            learned[key] = transaction["category"]
    return learned
def suggest_category(transaction_type, description, learned = None):
    if learned:
        key = (transaction_type, shop_name(description))
        if key in learned:
            return learned[key]
    if transaction_type == "+":
        categories = INCOME_CATEGORIES
    else:
        categories = EXPENSE_CATEGORIES

    for keyword in CATEGORY_KEYWORDS:
        category = CATEGORY_KEYWORDS[keyword]
        if keyword in description.upper() and category in categories:
            return category
    return "Uncategorised"
if __name__ == "__main__":
    suggest_category("-", "Mystery")