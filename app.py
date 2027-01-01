import streamlit as st
from Functions.Api_calls import load_ai_model
st.set_page_config(
    page_title="Book Inventory",
    page_icon="🕮",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.logo("images/Logo3.png", size="large")
load_ai_model()

pages = [
    st.Page("Pages/Home.py", title="🏠 Home"),
    st.Page("Pages/Search.py", title="🔎 Search Books"),
    st.Page("Pages/Inventory.py", title="📚 Inventory"),
    st.Page("Pages/Manually.py", title="➕ Add Book Manually"),
    st.Page("Pages/AI_Librarian.py", title="👾 AI Librarian"),
]

# Horizontal navigation at the top
navigation = st.navigation(pages, position="top")

navigation.run()