import streamlit as st
import pandas as pd
import os

st.title("Expense Tracker")
st.write("Manage your daily expenses")

# Load expenses
if os.path.exists("expenses.csv"):
    df = pd.read_csv("expenses.csv")
else:
    df = pd.DataFrame(columns=["Date", "Category", "Amount"])

# Add Expense
with st.form("expense_form"):
    date = st.date_input("Date")
    category = st.selectbox(
        "Category",
        ["Food", "Transport", "Shopping", "Education", "Other"]
    )
    amount = st.number_input("Amount", min_value=1)
    submit = st.form_submit_button("Add Expense")

if submit:
    new_data = pd.DataFrame(
        [[str(date), category, amount]],
        columns=["Date", "Category", "Amount"]
    )

    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv("expenses.csv", index=False)

    st.success("Expense Added Successfully!")
    st.rerun()

# Expense Summary
st.subheader("Expense Summary")
st.metric("Total Expenses", df["Amount"].sum())

# All Expenses
st.subheader("All Expenses")

if df.empty:
    st.info("No expenses added yet.")

else:
    st.dataframe(df)

    if not df.empty:
        st.bar_chart(df.groupby("Category")["Amount"].sum())

    st.subheader("Delete Expense")

    for idx, row in df.iterrows():

        col1, col2, col3, col4 = st.columns([2, 2, 2, 1])

        col1.write(row["Date"])
        col2.write(row["Category"])
        col3.write(row["Amount"])

        if col4.button("Delete", key=f"del_{idx}"):

            df = df.drop(index=idx).reset_index(drop=True)

            df.to_csv("expenses.csv", index=False)

            st.success("Expense Deleted Successfully!")
            st.rerun()
