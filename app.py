import streamlit as st
from supabase import create_client
from datetime import date

st.set_page_config(page_title="Expense Tracker", page_icon="💰", layout="centered")

# Connect to Supabase
url = st.secrets["SUPABASE_URL"]
key = st.secrets["SUPABASE_KEY"]
supabase = create_client(url, key)

# Load expenses
response = supabase.table("expenses").select("*").order("id", desc=True).execute()
expenses = response.data

# --- HEADER & TOTAL CARD ---
st.title("💰 Expense Tracker")
st.caption("Keep track of your daily expenses easily")

total_amount = sum(item["amount"] for item in expenses) if expenses else 0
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
        supabase.table("expenses").insert({
            "category": category,
            "amount": amount,
            "date": str(exp_date)
        }).execute()
        st.success(f"{category} expense of Rs. {amount:,.0f} saved!")
        st.rerun()

st.divider()

# --- VIEW & DELETE EXPENSES SECTION ---
st.subheader("📋 All Expenses")

if not expenses:
    st.info("No expenses found! Add a new expense above to get started.")
else:
    for exp in expenses:
        with st.container(border=True):
            c1, c2, c3 = st.columns([3, 1.5, 0.7])
            with c1:
                st.markdown(f"**{exp['category']}**")
                st.caption(f"📅 {exp['date']}")
            with c2:
                st.markdown(f"#### Rs. {exp['amount']:,.0f}")
            with c3:
                # Single item delete button
                if st.button("🗑️", key=f"del_{exp['id']}", help="Delete this expense"):
                    supabase.table("expenses").delete().eq("id", exp["id"]).execute()
                    st.rerun()

    # --- RESET ALL DATA SECTION ---
    st.divider()
    with st.expander("⚙️ Danger Zone (Reset All Data)"):
        st.warning("This will permanently delete all recorded expenses.")
        if st.button("🚨 Reset All Expenses", use_container_width=True):
            supabase.table("expenses").delete().neq("id", 0).execute()
            st.success("All expenses have been cleared!")
            st.rerun()
