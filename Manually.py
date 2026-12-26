import streamlit as st
from Functions.inventory_functions import add_to_inventory

def  Manually():
    
    st.title("✍️ Add New Book")

    with st.form("add_book_form"):

        title = st.text_input("Book Title *")

        author_name = st.text_input("Author Name")

        genre = st.selectbox(
            "Genre",
            options=[
                "Fiction",
                "Non-Fiction",
                "Mystery",
                "Romance",
                "Science Fiction",
                "Fantasy",
                "Biography",
                "History",
                "Horror",
                "Thriller",
                "Self-Help",
                "Children",
                "Young Adult",
                "Poetry",
                "Drama",
                "Other"
            ]
        )

        isbn = st.number_input(
            "ISBN *",
            min_value=0,
            step=1,
            value=0,
            format="%d"
        )

        cover_i = st.text_input(
            "Open Library Cover ID"
        )

        year = st.number_input(
            "Publication Year",
            min_value=1000,
            max_value=2100,
            step=1,
            value=2026
        )

        language = st.selectbox(
            "Language",
            options=["Eng","Arb"]
        )

        submitted = st.form_submit_button(
            "Add Book",
            type="primary"
        )

        if submitted:

            if not title or not isbn:

                st.error(
                    "Title and ISBN are required."
                )

            else:

                book = {
                    "title": title,
                    "author_name": author_name,
                    "genre": genre.strip(),
                    "isbn": isbn,
                    "cover_i": cover_i,
                    "year_published": year,
                    "language": language
                }

                if add_to_inventory(book):

                    st.success(
                        "Book added successfully!"
                    )

                else:

                    st.warning(
                        "Book already exists in inventory."
                    )