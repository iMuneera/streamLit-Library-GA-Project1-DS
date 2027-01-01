import streamlit as st

from Functions.Api_calls import format_genre, cover_url


# --------------------------------
# BORROWED BOOKS
# --------------------------------

def Borrowed_Books(borrowed_books):

    st.subheader("📕 Borrowed Books")

    if borrowed_books.empty:
        st.info("No borrowed books found.")
        return

    # Get all borrowed books
    books = borrowed_books.to_dict(orient="records")

    # Display 3 books per row
    for i in range(0, len(books), 3):


        cols = st.columns(3)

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
                        if isinstance(genre, str) and genre.strip()
                    ]

                    # Display genre badges
                    for genre in genres:
                        st.badge(genre, color="red")


# --------------------------------
# OVERDUE BOOK ALERTS
# --------------------------------

def Overdue_Alerts(overdue_books, today):

    if overdue_books.empty:
        return


    books = overdue_books.to_dict(orient="records")

    # Display 5 alerts per row
    for i in range(0, len(books), 5):

        cols = st.columns(5)

        for j, book in enumerate(books[i:i+5]):

            with cols[j]:

                late_days = (today - book["due_date"]).days

                st.error(
                    f"📕 {book['title']}\n\n"
                    f"Borrowed: {book['Date_borrowed'].date()}\n\n"
                    f"Due: {book['due_date'].date()}"
                    f" (overdue by {late_days} days)"
                )


# --------------------------------
# DUE SOON BOOK ALERTS
# --------------------------------

def Due_Soon_Alerts(due_soon_books, today):

    if due_soon_books.empty:
        return



    books = due_soon_books.to_dict(orient="records")

    # Display 5 alerts per row
    for i in range(0, len(books), 5):

        cols = st.columns(5)

        for j, book in enumerate(books[i:i+5]):

            with cols[j]:

                warn_days = (book["due_date"] - today).days

                st.warning(
                    f"📙 {book['title']}\n\n"
                    f"Borrowed: {book['Date_borrowed'].date()}\n\n"
                    f"Due: {book['due_date'].date()}"
                    f" (due in {warn_days} days)"
                )