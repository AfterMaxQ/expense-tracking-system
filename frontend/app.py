import requests
import streamlit as st
from add_update_ui import add_update_tab
from analytics_ui import analystics_tab


API_URL = "http://localhost:8001"

st.title("Expense Tracking System")

tab1, tab2 = st.tabs(["Add/update", "Analytics"])
with tab1:
    add_update_tab()
with tab2:
    analystics_tab()