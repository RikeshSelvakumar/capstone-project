import sqlite3
import pytest
from Functions.database_handler import create_table, add, add_many, get_all, update, delete

def make_transaction(transaction_id):
    return {
        "id": transaction_id,
        "description": "Bus ticket",
        "amount_pence": 300,
        "transaction_type": "-",
        "category": "Transport",
        "date": "2026-12-01",
        "bank": "Manual",
        "account": "Manual",
        "import_key": None,
    }

@pytest.fixture
def db(tmp_path):
    db_file = tmp_path / "test.db"
    create_table(db_file)
    return db_file

def test_update_changes_only_one_row(db):
    add(make_transaction("a"), db)
    add(make_transaction("b"), db)

    changed = make_transaction("a")
    changed["description"] = "Train ticket"
    update(changed, db)

    rows = {row["id"]: row for row in get_all(db)}
    assert rows["a"] == changed
    assert rows["b"] == make_transaction("b")

def test_bad_batch_saves_nothing(db):
    add(make_transaction("a"), db)
    with pytest.raises(sqlite3.IntegrityError):
        add_many([make_transaction("b"), make_transaction("a")], db)
    assert len(get_all(db)) == 1

def test_delete_removes_only_one_row(db):
    add(make_transaction("a"),db)
    add(make_transaction("b"),db)
    delete("a",db)
    assert get_all(db) == [make_transaction("b")]