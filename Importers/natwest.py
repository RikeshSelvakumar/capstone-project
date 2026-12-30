import csv
import io
from datetime import datetime
EXPECTED_COLUMNS = ["Date", "Type", "Description", "Value"]
NOT_NATWEST = "This doesn't look like a natwest statement"

def clean_description(text):
    parts = [" ".join(part.split()) for part in text.split(",")]
    return ", ".join(parts[:2])

def read_natwest(file):
    transactions = []
    try:
        text = file.read().decode("utf-8-sig")
    except UnicodeDecodeError:
        return None, NOT_NATWEST

    reader = csv.DictReader(io.StringIO(text))
    columns = reader.fieldnames or []
    for column in EXPECTED_COLUMNS:
        if column not in columns:
            return None, NOT_NATWEST
    for row in reader:
       transactions.append(convert_row(row))
    return transactions, None

def convert_row(row):
    pence = round(float(row["Value"].replace(",","")) * 100)
    return{
        "date": datetime.strptime(row["Date"].strip(), "%d %b %Y").date().isoformat(),
        "description": clean_description(row["Description"]),
        "raw description": row["Description"],
        "amount_pence": abs(pence),
        "transaction_type": "-" if pence < 0 else "+",
    }

if __name__ == "__main__":
    with open("statements/natwest_debit.csv", "rb") as file:
        rows, error = read_natwest(file)
        if error:
            print(error)
        else:
            print("Rows:", len(rows))