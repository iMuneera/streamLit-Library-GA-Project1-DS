
import streamlit as st
from Functions.inventory_functions import load_inventory
from Functions.Api_calls import format_genre,cover_url
def Home():
    
    st.title("📚 Book Inventory System")

    st.write("Welcome to the  library system !")

    inventory = load_inventory()

    available_books = inventory[inventory["status"] == "Available"]

    Total, Available, Borrowed = st.columns(3)

    Total.metric("Total Books",len(inventory))

    Available.metric("Available Books",len(available_books))

    Borrowed.metric( "Borrowed Books", len( inventory[inventory["status"] == "Borrowed"]))

    st.divider()

    st.subheader("Available Books")

    if available_books.empty:

        st.info("No available books found.")


    else:

        for index, book in available_books.iterrows():

            with st.container(border=True):

                col1, col2 = st.columns([1, 4])

                with col1:

                    url = cover_url(book["cover_i"])

                    if url:
                        st.image(url, width=110)

                with col2:

                    st.subheader(book["title"])

                    st.write( f"**Author:** {book['author_name']}")

                    st.write(f"**ISBN:** {book['isbn']}")

                    st.write( f"**Genre:** {format_genre(book['genre'])}")

                    st.success("Available")
