# Contains lists and dictionaries of data used in this project can be changed for your own interests
INCOME_CATEGORIES = [
    "Salary",
    "Side hustle",
    "Gifts",
    "Refunds",
    "Interest",
    "Benefits",
    "Other",
    "Uncategorised",
    "Transfer",
]
EXPENSE_CATEGORIES = [
    "Rent",
    "Bills",
    "Groceries",
    "Eating Out",
    "Transport",
    "Shopping",
    "Entertainment",
    "Subscriptions",
    "Health",
    "Education",
    "Savings",
    "Other",
    "Uncategorised",
    "Transfer",
]

CATEGORY_KEYWORDS = {
    # Specific names first, because the first match wins
    "UBER EATS": "Eating Out",
    "UBEREATS": "Eating Out",
    "AMAZON PRIME": "Subscriptions",
    "PRIME VIDEO": "Subscriptions",
    "TESCO MOBILE": "Bills",
    "TESCO PAY AT PUMP": "Transport",

    # Groceries
    "TESCO": "Groceries",
    "SAINSBURY": "Groceries",
    "ASDA": "Groceries",
    "ALDI": "Groceries",
    "LIDL": "Groceries",
    "MORRISONS": "Groceries",
    "WAITROSE": "Groceries",
    "ICELAND": "Groceries",
    "OCADO": "Groceries",
    "CO-OP": "Groceries",
    "M&S SIMPLY FOOD": "Groceries",
    "FARMFOODS": "Groceries",

    # Eating out
    "DELIVEROO": "Eating Out",
    "JUST EAT": "Eating Out",
    "MCDONALD": "Eating Out",
    "BURGER KING": "Eating Out",
    "KFC": "Eating Out",
    "SUBWAY": "Eating Out",
    "NANDO": "Eating Out",
    "GREGGS": "Eating Out",
    "PRET A MANGER": "Eating Out",
    "COSTA COFFEE": "Eating Out",
    "STARBUCKS": "Eating Out",
    "CAFFE NERO": "Eating Out",
    "DOMINO": "Eating Out",
    "PIZZA": "Eating Out",
    "WETHERSPOON": "Eating Out",
    "WAGAMAMA": "Eating Out",

    # Transport
    "TFL TRAVEL": "Transport",
    "TRAINLINE": "Transport",
    "RAILWAY": "Transport",
    "NATIONAL EXPRESS": "Transport",
    "STAGECOACH": "Transport",
    "ARRIVA": "Transport",
    "UBER": "Transport",
    "BOLT.EU": "Transport",
    "SHELL": "Transport",
    "ESSO": "Transport",
    "TEXACO": "Transport",
    "RINGGO": "Transport",
    "DVLA": "Transport",

    # Subscriptions
    "NETFLIX": "Subscriptions",
    "SPOTIFY": "Subscriptions",
    "DISNEY PLUS": "Subscriptions",
    "YOUTUBE": "Subscriptions",
    "APPLE.COM/BILL": "Subscriptions",
    "AUDIBLE": "Subscriptions",

    # Bills
    "COUNCIL TAX": "Bills",
    "TV LICENCE": "Bills",
    "BRITISH GAS": "Bills",
    "OCTOPUS ENERGY": "Bills",
    "EDF ENERGY": "Bills",
    "SCOTTISHPOWER": "Bills",
    "THAMES WATER": "Bills",
    "VODAFONE": "Bills",
    "GIFFGAFF": "Bills",
    "VIRGIN MEDIA": "Bills",
    "EE LIMITED": "Bills",

    # Shopping
    "AMAZON": "Shopping",
    "AMZN": "Shopping",
    "EBAY": "Shopping",
    "ARGOS": "Shopping",
    "PRIMARK": "Shopping",
    "IKEA": "Shopping",
    "JOHN LEWIS": "Shopping",
    "CURRYS": "Shopping",
    "ASOS": "Shopping",
    "VINTED": "Shopping",
    "SPORTS DIRECT": "Shopping",
    "JD SPORTS": "Shopping",
    "TK MAXX": "Shopping",
    "WATERSTONES": "Shopping",

    # Entertainment
    "ODEON": "Entertainment",
    "CINEWORLD": "Entertainment",
    "TICKETMASTER": "Entertainment",
    "STEAMGAMES": "Entertainment",
    "PLAYSTATION": "Entertainment",
    "NINTENDO": "Entertainment",
    "XBOX": "Entertainment",

    # Health
    "BOOTS": "Health",
    "SUPERDRUG": "Health",
    "PHARMACY": "Health",
    "DENTAL": "Health",
    "SPECSAVERS": "Health",
    "PUREGYM": "Health",
    "THE GYM": "Health",

    # Education
    "UNIVERSITY": "Education",
    "UDEMY": "Education",
    "COURSERA": "Education",

    # Savings
    "MONEYBOX": "Savings",
    "VANGUARD": "Savings",
    "TRADING 212": "Savings",

    # Income
    "SALARY": "Salary",
    "PAYROLL": "Salary",
    "REFUND": "Refunds",
    "INTEREST": "Interest",
    "UNIVERSAL CREDIT": "Benefits",
    "CHILD BENEFIT": "Benefits",

    # From my own statements
    "WAGES": "Salary",
    "AVIVA": "Bills",
    "O2": "Bills",
    "ACC-NWESTMSTR": "Transfer",
    "SANTANDER": "Transfer",
    "STOCKS": "Transfer",
    "A/C": "Bills",
}