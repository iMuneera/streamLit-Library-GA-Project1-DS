import streamlit as st
from datetime import date
from Functions.inventory_functions import add_to_inventory


#TODO Add image upload functionality for cover image
def Manually():

    st.title("✍️ Add New Book")

    with st.form("add_book_form"):

        isbn = st.text_input("ISBN")

        title = st.text_input("Book Title")

        author_name = st.text_input("Author Name")

        genre = st.selectbox(
            "Genre",
            options=[
                "Fiction", "Non-Fiction", "Mystery",
                "Romance", "Science Fiction", "Fantasy",
                "Biography", "History", "Horror",
                "Thriller", "Self-Help", "Children",
                "Young Adult", "Poetry", "Drama", "Other"
            ]
        )

        cover_i = st.text_input("Open Library Cover ID")

        year = st.number_input( "Publication Year", min_value=1000,max_value=2100,step=1,value=date.today().year)
        language = st.selectbox( "Language",
            options=[
                "Eng", "Arb", "Fre", "Ger", "Spa",
                "It", "Por", "Tur", "Rus", "Chi",
                "Jpn", "Kor", "Hin", "Urdu", "Other"
            ]
        )

        submitted = st.form_submit_button("Add Book",type="primary")

    if submitted:
        isbn = isbn.strip()
        title = title.strip()

        if not isbn and not title:
            st.error("ISBN or Title is required.")
            st.stop()

        book_data = {
            "title": title,
            "author_name": author_name.strip(),
            "genre": genre,
            "isbn": isbn if isbn else [],
            "cover_i": cover_i.strip(),
            "year_published": year,
            "language": language
        }

        # Add to inventory
        if add_to_inventory(book_data):
            st.success("Book added successfully!")
        else:
            st.warning("Book already exists in inventory.")

Manually()