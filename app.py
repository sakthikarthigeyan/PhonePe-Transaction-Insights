import streamlit as st
import matplotlib.pyplot as plt
from analysis.analytics import top_states, transaction_categories, yearly_trend

st.set_page_config(page_title="PhonePe Transaction Insights", layout="wide")

st.title("📱 PhonePe Transaction Insights Dashboard")

menu = st.sidebar.selectbox(
    "Select Analysis",
    ["Top States", "Transaction Categories", "Yearly Trend"]
)

# Top States
if menu == "Top States":
    df = top_states()
    st.subheader("Top 10 Performing States")
    st.dataframe(df)

    plt.figure()
    plt.bar(df["state"], df["total_amount"])
    plt.xticks(rotation=90)
    plt.title("Top States by Transaction Amount")
    st.pyplot(plt)

# Transaction Categories
elif menu == "Transaction Categories":
    df = transaction_categories()
    st.subheader("Transaction Category Performance")
    st.dataframe(df)

    plt.figure()
    plt.pie(df["total_amount"], labels=df["transaction_type"], autopct="%1.1f%%")
    plt.title("Category Share")
    st.pyplot(plt)

# Yearly Trend
elif menu == "Yearly Trend":
    df = yearly_trend()
    st.subheader("Yearly Transaction Growth")
    st.dataframe(df)

    plt.figure()
    plt.plot(df["year"], df["total_amount"], marker='o')
    plt.title("Yearly Growth")
    st.pyplot(plt)