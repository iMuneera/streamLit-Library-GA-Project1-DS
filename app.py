import streamlit as st

st.set_page_config(
    page_title="Book Inventory",
    page_icon="🕮",
    layout="wide"
)

st.logo("Logo.png", size="large")


pages = [
    st.Page("Pages/Home.py", title="🏠 Home"),
    st.Page("Pages/Search.py", title="🔎 Search Books"),
    st.Page("Pages/Inventory.py", title="📚 Inventory"),
    st.Page("Pages/Manually.py", title="➕ Add Book Manually"),
      st.Page("Pages/AI_Librarian.py", title="👾 AI Librarian"),
]

navigation = st.navigation(pages, position="sidebar")
navigation.run()