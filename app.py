import streamlit as st
import json
import os
from datetime import date

# Page configuration for a clean mobile and desktop layout
st.set_page_config(page_title="Expense Tracker", page_icon="💰", layout="centered")

FILE_NAME = "expenses.json"

# --- 1. LOAD AND SAVE DATA FUNCTIONS ---
def load_expenses():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_expenses(expenses):
    with open(FILE_NAME, "w") as file:
        json.dump(expenses, file, indent=4)

# Load existing expenses
expenses = load_expenses()

# --- 2. APP HEADER & TOTAL SUMMARY CARD ---
st.title("💰 Expense Tracker")
st.caption("Keep track of your daily expenses easily")

# Display total expenses at the top
total_amount = sum(item["amount"] for item in expenses)
st.metric(label="📊 Total Expenses", value=f"Rs. {total_amount:,.0f}")

st.divider()

# --- 3. ADD EXPENSE SECTION ---
st.subheader("➕ Add New Expense")

with st.form("expense_form", clear_on_submit=True):
    category = st.selectbox(
        "Select Category:",
        ["🍔 Food", "🚗 Transport", "💡 Bills", "🛍️ Shopping"]
    )
    
    col1, col2 = st.columns(2)
    with col1:
        amount = st.number_input("Amount (Rs.):", min_value=1.0, step=50.0)
    with col2:
        exp_date = st.date_input("Date:", value=date.today())

    submitted = st.form_submit_button("✅ Save Expense", use_container_width=True, type="primary")

    if submitted:
        new_expense = {
            "category": category,
            "amount": amount,
            "date": str(exp_date)
        }
        expenses.append(new_expense)
        save_expenses(expenses)
        st.success(f"{category} expense of Rs. {amount:,.0f} added successfully!")
        st.rerun()

st.divider()

# --- 4. VIEW EXPENSES SECTION ---
st.subheader("📋 All Expenses")

if len(expenses) == 0:
    st.info("No expenses found! Add a new expense above to get started.")
else:
    # Show the most recent expense at the top
    for index, exp in enumerate(reversed(expenses)):
        with st.container(border=True):
            c1, c2 = st.columns([3, 1])
            with c1:
                st.markdown(f"**{exp['category']}**")
                st.caption(f"📅 {exp['date']}")
            with c2:
                st.markdown(f"### Rs. {exp['amount']:,.0f}")