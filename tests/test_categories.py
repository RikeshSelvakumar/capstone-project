from Functions.categories import learn_categories, suggest_category


def test_known_shop():
    assert suggest_category("-", "Tesco Stores 1234") == "Groceries"


def test_unknown_shop():
    assert suggest_category("-", "Mystery Shop") == "Uncategorised"


def test_refund_is_labelled_refunds():
    assert suggest_category("+", "TESCO REFUND") == "Refunds"


def test_learns_from_my_choice():
    saved = [{"transaction_type": "-", "description": "CORNER CAFE 88", "category": "Eating Out"}]
    learned = learn_categories(saved)
    assert suggest_category("-", "CORNER CAFE 91", learned) == "Eating Out"