import uuid
from datetime import date

import streamlit as st

from Data.categories import INCOME_CATEGORIES, EXPENSE_CATEGORIES
from Functions.categories import suggest_category, learn_categories
from Functions.checks import check_inputs
from Functions.database_handler import add, create_table, get_all, add_many, update, delete
from Importers.natwest import read_natwest
from Functions.import_statement import prepare_import
ACCOUNTS = {
    "Natwest debit": {"bank": "Natwest", "reader": read_natwest},
}
@st.dialog("Import statement")
def import_dialog():
    # Import statement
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
            prepared = prepare_import(imported, account, ACCOUNTS[account]["bank"],learn_categories(get_all()))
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
                    st.rerun()

@st.dialog("Add transaction")
def add_dialog():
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
        errors, clean_category,clean_amount, clean_description, clean_date = check_inputs(
            transaction_type,category,amount,description,entered_date
        )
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
st.title("Personal Finance Tracker")

create_table()

with st.container(horizontal=True, horizontal_alignment="right"):
    if st.button("Add transaction"):
        add_dialog()
    if st.button("Import statement"):
        import_dialog()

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
    if st.button("Suggest categories"):
        learned = learn_categories(transactions)
        for transaction in transactions:
            if transaction["category"] == "Uncategorised":
                suggestion = suggest_category(transaction["transaction_type"],transaction["description"], learned)
                update({
                    **transaction,
                    "category": suggestion,
                })
        st.rerun()

    event = st.dataframe(
        rows,
        hide_index=True,
        on_select="rerun",
        selection_mode="single-row",
    )
    selected = event.selection.rows
    if selected:
        chosen = transactions[selected[0]]
        st.write(chosen["description"])
        if chosen["transaction_type"] == "+":
            edit_categories = INCOME_CATEGORIES
        else:
            edit_categories = EXPENSE_CATEGORIES
        with st.form(f"edit_{chosen['id']}"):
            new_description = st.text_input("Description", value=chosen["description"])
            new_amount = st.text_input("Amount (£)", value=f"{chosen['amount_pence']/100:.2f}")
            new_category = st.selectbox(
                "Category",
                edit_categories,
                index = edit_categories.index(chosen["category"]),
            )
            new_date = st.date_input(
                "Date",
                value=date.fromisoformat(chosen["date"]),
                format="DD/MM/YYYY",
            )
            save = st.form_submit_button("Save changes")
        if save:
            errors, clean_category,clean_amount, clean_description, clean_date = check_inputs(
                    chosen["transaction_type"],new_category,new_amount,new_description,new_date
                )
            if errors:
                for error in errors:
                    st.error(error)
            else:
                update({
                    **chosen,
                    "description": clean_description,
                    "amount_pence": clean_amount,
                    "category": clean_category,
                    "date": clean_date,
                })
                st.rerun()
        confirm = st.checkbox("Yes delete this transaction", 
                                key=f"confirm_{chosen['id']}"
                            )
        if st.button("Delete", disabled=not confirm):
            delete(chosen["id"])
            st.rerun()
        