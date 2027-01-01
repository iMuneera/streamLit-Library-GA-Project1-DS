import streamlit as st

from Functions.Api_calls import format_genre, cover_url


def Available_Books(available_books):

    st.subheader("📗 Available Books")

    if available_books.empty:
        st.info("No available books found.")
        return

    # Get ALL available books
    books = available_books.to_dict(orient="records")

    # Display 3 books per row
    for i in range(0, len(books), 3):

        # Create 3 columns for each row
        cols = st.columns(3)

        # Get the next 3 books
        row_books = books[i:i+3]

        for j, book in enumerate(row_books):

            with cols[j]:

                with st.container(border=True):

                    # Book Cover
                    url = cover_url(book["cover_i"])

                    if url:
                        st.image(url, width=100)

                    # Book Details
                    st.markdown(f"#### {book['title']}")

                    st.caption(f"Author: {book['author_name']}")
                    st.caption(f"ISBN: {book['isbn']}")

                    # Maximum 3 genres
                    genres = format_genre(book["genre"])

                    if isinstance(genres, str):
                        genres = genres.split(",")

                    if not genres:
                        genres = []

                    genres = [
                        genre.strip()
                        for genre in genres[:3]
                        if isinstance(genre, str) and genre       ]

                    # Display genre badges
                    for genre in genres:
                        st.badge(genre, color="blue")