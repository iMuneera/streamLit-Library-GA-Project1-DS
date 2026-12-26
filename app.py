import streamlit as st
import pandas as pd

from pathlib import Path
from datetime import date



import Home, Inventory, Manually,Search
# ----------------------------------
# CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="Book Inventory",
    page_icon="📚",
    layout="wide"
)





# ----------------------------------
# SIDEBAR
# ----------------------------------

st.sidebar.title("📚 Book Management")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Search Books",
        "Inventory",
        "Add Book Manually"
    ]
)

# ----------------------------------
# HOME PAGE
# ----------------------------------

if page == "Home":
   Home.Home()
# ----------------------------------
# SEARCH BOOKS PAGE
# ----------------------------------

elif page == "Search Books":
    Search.Search()

# ----------------------------------
# INVENTORY PAGE
# ----------------------------------

elif page == "Inventory":
   Inventory.Inventory()

# ----------------------------------
# MANUALLY ADD BOOK
# ----------------------------------

elif page == "Add Book Manually":
       Manually.Manually()