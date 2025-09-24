import requests
import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

API_URL = "http://localhost:8001"


def analystics_tab():
    st.subheader("Expense Analytics")

    # Date range selection
    col1, col2 = st.columns(2)
    with col1:
        start_date = st.date_input("Start Date", datetime(2024, 8, 1))
    with col2:
        end_date = st.date_input("End Date", datetime(2024, 8, 5))

    if st.button("Get Analytics"):
        payload = {
            "start_date": start_date.strftime("%Y-%m-%d"),
            "end_date": end_date.strftime("%Y-%m-%d")
        }

        response = requests.post(f"{API_URL}/analytics/", json=payload)

        if response.status_code == 200:
            data = response.json()

            if data:
                # Create DataFrame
                df = pd.DataFrame(data)

                # Display table
                st.subheader("Expense Summary by Category")
                st.dataframe(df, use_container_width=True)

                # Display bar chart
                st.subheader("Expense Distribution")
                fig = px.bar(
                    df,
                    x='category',
                    y='total',
                    title="Expenses by Category",
                    labels={'total': 'Amount ($)', 'category': 'Category'}
                )
                st.plotly_chart(fig, use_container_width=True)
            else:
                st.info("No data found for the selected date range.")
        else:
            st.error("Failed to retrieve analytics data.")