import streamlit as st
from Functions.inventory_functions import add_to_inventory
from Functions.Api_calls import search_books,format_genre,get_first,cover_url
def Search():

    st.title("🔎 Search Books")

    title = st.text_input( "Enter book title", placeholder="Search for a book..." )

    if st.button("Search", type="primary"):

        if title.strip():

            try:

                with st.spinner("Searching books..."):

                    books = search_books(title.strip())

                st.session_state["search_results"] = books

                if not books:
                    st.warning("No books found.")

            except requests.RequestException as error:

                st.error(f"Search failed: {error}")

                st.session_state["search_results"] = []

        else:

            st.warning("Please enter a book title.")

    books = st.session_state.get("search_results",[])

    for index, book in enumerate(books):

        book_title = book.get("title", "Unknown")

        author = get_first( book.get("author_name"),"Unknown")

        year = book.get("first_publish_year", "")

        isbn = get_first( book.get("isbn"))

        language = get_first(book.get("language") )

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

                st.write(f"**ISBN:** {isbn or 'Not available'}")

                with st.expander("Book Details"):

                    st.write( f"**Language:** {language}")

                    st.write(f"**Genre:** {format_genre(genre)}" )

                    st.write( f"**Published:** {year}")

                if st.button("Add to Inventory", key=f"add_{index}"):
                    new_book = {
                        "title": book_title, "author_name": author,  "genre": format_genre(genre),
                        "isbn": isbn,"cover_i": cover_i,
                        "year_published": year, "language": language}

                    if add_to_inventory(new_book):
                        st.success( f"{book_title} added successfully!" )

                    else:
                        st.warning( "Book already exists in inventory."  )

