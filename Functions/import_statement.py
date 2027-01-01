import uuid
from Functions.categories import suggest_category
def prepare_import(imported, account, bank, learned=None):
    seen = {}
    prepared = []
    for transaction in imported:
        base = "|".join([
            account,
            transaction["date"],
            transaction["raw description"],
            transaction["transaction_type"],
            str(transaction["amount_pence"]),
        ])
        seen[base] = seen.get(base, 0) + 1
        prepared.append({
            **transaction,
            "id": str(uuid.uuid4()),
            "category": suggest_category(transaction["transaction_type"], transaction["description"],learned),
            "bank": bank,
            "account": account,
            "import_key": f"{base}|{seen[base]}",
        })
    return prepared