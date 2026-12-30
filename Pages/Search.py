import streamlit as st
import requests
import pandas as pd

from Functions.inventory_functions import add_to_inventory
from Functions.Api_calls import (
    search_books,
    format_genre,
    get_first,
    cover_url
)


def Search():

    # ----------------------------------
    # Initialize Session State
    # ----------------------------------

    if "search_results" not in st.session_state:
        st.session_state["search_results"] = []

    if "saved_books" not in st.session_state:
        st.session_state["saved_books"] = []

    if "search_title" not in st.session_state:
        st.session_state["search_title"] = ""

    # ----------------------------------
    # Page Title
    # ----------------------------------

    st.title("🔎 Search Books")

    # ----------------------------------
    # Search Input
    # ----------------------------------

    title = st.text_input(
        "Enter book title",
        placeholder="Search for a book...",
        key="search_title"
    )

    if st.button("Search", type="primary"):

        if title.strip():

            try:

                with st.spinner("Searching books..."):
                    books = search_books(title.strip())

                st.session_state["search_results"] = books or []

                if not books:
                    st.warning("No books found.")

            except requests.RequestException as error:

                st.error(f"Search failed: {error}")

                # Keep previous results if search fails

        else:
            st.warning("Please enter a book title.")

    # ----------------------------------
    # Get Search Results
    # ----------------------------------

    books = st.session_state["search_results"]

    # ----------------------------------
    # Display Search Results
    # ----------------------------------

    for index, book in enumerate(books):

        book_title = book.get("title", "Unknown")

        author = get_first(
            book.get("author_name"),
            "Unknown"
        )

        year = book.get("first_publish_year", "")

        isbn = get_first(book.get("isbn"))

        language = get_first(book.get("language"))

        genre = book.get("subject", [])

        cover_i = book.get("cover_i", "")

        with st.container(border=True):

            col1, col2 = st.columns([1, 4])

            with col1:

                url = cover_url(cover_i)

                if url:
                    st.image(url, width=120)

            with col2:

                st.subheader(book_title)

                st.write(f"**Author:** {author}")

                st.write(f"**Year:** {year}")

                st.write(
                    f"**ISBN:** {isbn or 'Not available'}"
                )

                with st.expander("Book Details"):

                    st.write(f"**Language:** {language}")

                    st.write(
                        f"**Genre:** {format_genre(genre)}"
                    )

                    st.write(f"**Published:** {year}")

                # ----------------------------------
                # Add Book to Inventory
                # ----------------------------------

                if st.button( "Add to Inventory",key=f"add_{index}"):

                    new_book = {
                        "title": book_title,
                        "author_name": author,
                        "genre": format_genre(genre),
                        "isbn": isbn,
                        "cover_i": cover_i,
                        "year_published": year,
                        "language": language
                    }

                    if add_to_inventory(new_book):

                        # Save title and ISBN in Session State
                        st.session_state["saved_books"].append({
                            "title": book_title,
                            "isbn": isbn
                        })

                        # Remove added book from search results
                        st.session_state["search_results"].pop(index)

                        st.toast(
                            f"{book_title} added successfully!"
                        )

                        st.rerun()

                    else:

                        st.warning(
                            "Book already exists in inventory."
                        )

    # ----------------------------------
    # Display Saved Books
    # ----------------------------------

    st.divider()

    st.subheader("📚 Books Added This Session")

    saved_books = st.session_state["saved_books"]

    if saved_books:

        df = pd.DataFrame(saved_books)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.write(
            f"**Total books added:** {len(saved_books)}"
        )

    else:

        st.info("No books added during this session.")

    # ----------------------------------
    # View All Session State
    # ----------------------------------

    with st.expander("🔍 View Session State"):

        st.json(st.session_state.to_dict())

Search()