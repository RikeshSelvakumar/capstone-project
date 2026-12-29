import streamlit as st
from Functions.database_handler import create_table, get_all
st.title("Personal Finance Tracker")

create_table()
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
            "Account": transaction["account"]
        })
    st.dataframe(rows, hide_index=True)