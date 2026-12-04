import streamlit as st
from streamlit_gsheets import GSheetsConnection
import pandas as pd
from datetime import date

# Page configuration
st.set_page_config(page_title="Expense Tracker", page_icon="💰", layout="centered")

# Connect to Google Sheets
conn = st.connection("gsheets", type=GSheetsConnection)

# Load existing data from Google Sheet
def load_expenses():
    df = conn.read(ttl=0)
    df = df.dropna(how="all")
    return df

df = load_expenses()

# --- APP HEADER & TOTAL CARD ---
st.title("💰 Expense Tracker")
st.caption("Keep track of your daily expenses easily")

total_amount = df["amount"].sum() if not df.empty else 0
st.metric(label="📊 Total Expenses", value=f"Rs. {total_amount:,.0f}")

st.divider()

# --- ADD EXPENSE SECTION ---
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
        new_row = pd.DataFrame([{
            "category": category,
            "amount": amount,
            "date": str(exp_date)
        }])
        updated_df = pd.concat([df, new_row], ignore_index=True)
        conn.update(data=updated_df)
        st.success(f"{category} expense of Rs. {amount:,.0f} saved permanently!")
        st.rerun()

st.divider()

# --- VIEW EXPENSES SECTION ---
st.subheader("📋 All Expenses")

if df.empty:
    st.info("No expenses found! Add a new expense above to get started.")
else:
    for index, row in df.iloc[::-1].iterrows():
        with st.container(border=True):
            c1, c2 = st.columns([3, 1])
            with c1:
                st.markdown(f"**{row['category']}**")
                st.caption(f"📅 {row['date']}")
            with c2:
                st.markdown(f"### Rs. {row['amount']:,.0f}")
