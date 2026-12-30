import io

from Importers.natwest import read_natwest

SAMPLE = b"""Date,Type,Description,Value,Balance,Account Name,Account Number
05 Dec 2026,POS,"CORNER SHOP , LONDON , REF123",-12.50,87.50,Test Person,000000-00000000
06 Dec 2026,BAC,"TEST EMPLOYER , WAGES","1,200.10",1287.60,Test Person,000000-00000000
"""


def test_reads_transactions():
    transactions, error = read_natwest(io.BytesIO(SAMPLE))
    assert error is None
    assert len(transactions) == 2

    purchase = transactions[0]
    assert purchase["date"] == "2026-12-05"
    assert purchase["description"] == "CORNER SHOP, LONDON"
    assert purchase["amount_pence"] == 1250
    assert purchase["transaction_type"] == "-"

    wages = transactions[1]
    assert wages["amount_pence"] == 120010
    assert wages["transaction_type"] == "+"


def test_rejects_other_files():
    transactions, error = read_natwest(io.BytesIO(b"Name,Age\nSam,30\n"))
    assert transactions is None
    assert error