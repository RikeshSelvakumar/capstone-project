import uuid
from datetime import date

import streamlit as st

from Data.categories import INCOME_CATEGORIES, EXPENSE_CATEGORIES
from Functions.checks import check_amount, check_category, check_date, check_description
from Functions.database_handler import add, create_table, get_all, add_many
from Importers.natwest import read_natwest
from Functions.import_statement import prepare_import
# TODO: Right now the transactions aren't implemented as categories they are all being assigned as uncategorised
ACCOUNTS = {
    "Natwest debit": {"bank": "Natwest", "reader": read_natwest},
}
st.title("Personal Finance Tracker")

create_table()
# Form
st.subheader("Add a transaction")
choice = st.radio("Type", ["Expense", "Income"], horizontal=True)
if choice == "Income":
    transaction_type = "+"
    categories = INCOME_CATEGORIES
else:
    transaction_type = "-"
    categories = EXPENSE_CATEGORIES

with st.form("add_transaction"):
    description = st.text_input("Description")
    amount = st.text_input("Amount (£)")
    category = st.selectbox("Category", categories)
    entered_date = st.date_input("Date", value=date.today(), format="DD/MM/YYYY")
    submitted = st.form_submit_button("Add transaction")
# Button functionality
if submitted:
    clean_category, category_error = check_category(transaction_type, category)
    clean_amount, amount_error = check_amount(amount)
    clean_description, description_error = check_description(description)
    clean_date, date_error = check_date(entered_date)
    error_list = [description_error, amount_error, category_error, date_error]
    errors = []
    for error in error_list:
        if error:
            errors.append(error)
    if errors:
        for error in errors:
            st.error(error)
    else:
        add({
            "id": str(uuid.uuid4()),
            "description": clean_description,
            "amount_pence": clean_amount,
            "transaction_type": transaction_type,
            "category": clean_category,
            "date": clean_date,
            "bank": "Manual",
            "account": "Manual",
        })
        st.rerun()
        
# Import statement
with st.expander("Import statement"):
    account = st.selectbox("Account", ACCOUNTS)
    file = st.file_uploader("Attach your statement", type="csv")
    if file is not None:
        file.seek(0)
        reader = ACCOUNTS[account]["reader"]
        imported, error = reader(file)
        if error:
            st.error(error)
        else:
            st.write(f"Read {len(imported)} transactions")
            prepared = prepare_import(imported, account, ACCOUNTS[account]["bank"])
            saved_keys = {transaction["import_key"] for transaction in get_all()}
            new = [transaction for transaction in prepared if transaction["import_key"] not in saved_keys]
            st.write(f"{len(new)} new, {len(prepared) - len(new)} already in the tracker")
            if new:
                preview = []
                for transaction in new:
                    sign = "-" if transaction["transaction_type"] == "-" else ""
                    preview.append({
                        "Date": transaction["date"],
                        "Description": transaction["description"],
                        "Amount": f"{sign}£{transaction["amount_pence"]/100:,.2f}",
                    })
                st.dataframe(preview, hide_index=True)
                if st.button("Add to my tracker"):
                    add_many(new)
transactions = get_all()

if not transactions:
    st.info("No transactions yet.")
else:
    rows = []
    for transaction in transactions:
        rows.append({
            "Date": transaction["date"],
            "Description": transaction["description"],
            "Amount": f"£{transaction["amount_pence"] / 100:,.2f}",
            "Type": f"{"Income" if transaction["transaction_type"] == "+" else "Expense"}",
            "Category": transaction["category"],
            "Account": transaction["account"],
        })
    st.dataframe(rows, hide_index=True)