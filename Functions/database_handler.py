import os
import sqlite3
from contextlib import closing

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_FILE = os.path.join(PROJECT_DIR, "Data", "tracker.db")
CREATE_TABLE_COMMAND = """
            CREATE TABLE IF NOT EXISTS transactions (
                    id TEXT PRIMARY KEY,
                    description TEXT,
                    amount_pence INTEGER NOT NULL,
                    transaction_type TEXT NOT NULL,
                    category TEXT NOT NULL,
                    date TEXT NOT NULL,
                    bank TEXT NOT NULL,
                    account TEXT NOT NULL,
                    import_key TEXT UNIQUE
                )
            """
ADD_COMMAND = """
    INSERT INTO transactions (id, description, amount_pence, transaction_type,
                              category, date, bank, account, import_key)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
"""

UPDATE_COMMAND = """
            UPDATE transactions
            SET description = ?, 
                amount_pence = ?,
                transaction_type = ?,
                category = ?,
                date = ?,
                bank = ?,
                account = ?
            WHERE id = ?
            """


def database_connector(sql_command: str, db_file, values=()):
    with closing(sqlite3.connect(db_file)) as conn:
        with conn:
            conn.execute(sql_command, values)

def get_transaction_values(transaction):
    return (
        transaction["id"],
        transaction["description"],
        transaction["amount_pence"],
        transaction["transaction_type"],
        transaction["category"],
        transaction["date"],
        transaction["bank"],
        transaction["account"],
        transaction.get("import_key"),
    )

def create_table(db_file=DB_FILE):
    """
    With closing as conn opens the database and names the connection as conn,
    closing makes sure its closed at the end even if it fails
    This sends a command to the database
    """
    database_connector(CREATE_TABLE_COMMAND, db_file)

def add(transaction, db_file=DB_FILE):
    database_connector(ADD_COMMAND, db_file, get_transaction_values(transaction))

def add_many(transactions, db_file=DB_FILE):
    all_values = [get_transaction_values(transaction) for transaction in transactions]
    with closing(sqlite3.connect(db_file)) as conn:
        with conn:
            conn.executemany(ADD_COMMAND, all_values)
def get_all(db_file=DB_FILE):
    with closing(sqlite3.connect(db_file)) as conn:
        conn.row_factory = sqlite3.Row
        rows = conn.execute("SELECT * FROM transactions ORDER BY date DESC").fetchall()
        return [dict(row) for row in rows]

def delete(transaction_id, db_file=DB_FILE):
    database_connector(
        "DELETE FROM transactions WHERE id = ?",
        db_file,
        (transaction_id,),
    )

def update(transaction, db_file=DB_FILE):
    database_connector(
        UPDATE_COMMAND, 
        db_file,
        (
            transaction["description"],
            transaction["amount_pence"],
            transaction["transaction_type"],
            transaction["category"],
            transaction["date"],
            transaction["bank"],
            transaction["account"],
            transaction["id"],
        ),
    )
if __name__ == "__main__":
    practice_db = os.path.join(PROJECT_DIR, "Data", "practice.db")

    # Start fresh each run
    if os.path.exists(practice_db):
        os.remove(practice_db)

    create_table(practice_db)

    # Add + sort test
    add({
        "id": "test-2",
        "description": "Bus ticket",
        "amount_pence": 300,
        "transaction_type": "-",
        "category": "Transport",
        "date": "2026-12-01",
        "bank": "Manual",
        "account": "Manual",
    }, practice_db)

    add({
        "id": "test-1",
        "description": "Sainsbury's",
        "amount_pence": 1250,
        "transaction_type": "-",
        "category": "Groceries",
        "date": "2026-12-28",
        "bank": "Manual",
        "account": "Manual",
    }, practice_db)

    for transaction in get_all(practice_db):
        print(transaction)
    # Delete test
    delete("test-1", practice_db)
    for transaction in get_all(practice_db):
        print(transaction)
    # Update test
    transaction = get_all(practice_db)[0]
    transaction["description"] = "Train ticket"
    transaction["category"] = "Other"
    update(transaction, practice_db)

    print("After update:")
    for transaction in get_all(practice_db):
        print(transaction)
    # Add many test
    good = {**transaction, "id": "test-3"}
    repeat = {**transaction, "id": "test-2"}

    try:
        add_many([good, repeat], practice_db)
    except sqlite3.IntegrityError as error:
        print("Refused:", error)
    print("Rows after bad batch:", len(get_all(practice_db)))

    add_many([good, {**transaction, "id": "test-4"}], practice_db)
    print("Rows after good batch:", len(get_all(practice_db)))

"""
SQL part explained
Makes a table called transactions 
PRIMARY KEY - essentially the id of the row of the database
NOT NULL - Can't be left empty
UNIQUE - No 2 rows can have the same value
"""