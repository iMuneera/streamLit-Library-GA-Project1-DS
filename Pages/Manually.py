import streamlit as st
from Functions.inventory_functions import add_to_inventory
from Functions.Api_calls import search_books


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

        year = st.number_input(
            "Publication Year",
            min_value=1000,
            max_value=2100,
            step=1,
            value=2026
        )

        language = st.selectbox(
            "Language",
            options=["Eng", "Arb"]
        )

        submitted = st.form_submit_button(
            "Add Book",
            type="primary"
        )

    if submitted:

        isbn = isbn.strip()
        title = title.strip()

        if not isbn and not title:
            st.error("ISBN or Title is required.")
            st.stop()

        # Search Open Library
        if isbn:
            books = search_books(isbn=isbn)
        else:
            books = search_books(title=title)

        # If API finds a book
        if books:

            book = books[0]

            book_data = {
                "title": book.get("title") or title,
                "author_name": book.get("author_name") or [author_name],
                "genre": book.get("subject") or [genre],
                "isbn": book.get("isbn") or ([isbn] if isbn else []),
                "cover_i": book.get("cover_i") or cover_i,
                "year_published": book.get("first_publish_year") or year,
                "language": book.get("language") or [language]
            }

        # If API doesn't find a book
        else:

            st.warning("Book not found in Open Library. Using manual information.")

            book_data = {
                "title": title,
                "author_name": [author_name[0]] if author_name else [],
                "genre": [genre[0]],
                "isbn": [isbn[0]] if isbn else [],
                "cover_i": cover_i,
                "year_published": year,
                "language": [language]
            }

        # Add to inventory
        if add_to_inventory(book_data):

            st.success("Book added successfully!")

        else:

            st.warning("Book already exists in inventory.")


Manually()