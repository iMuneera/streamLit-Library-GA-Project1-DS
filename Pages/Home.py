import streamlit as st
import pandas as pd
from datetime import date, timedelta
from Functions.inventory_functions import load_inventory
from Functions.Api_calls import format_genre, cover_url
import os

def Home():
    print(os.getenv("API") is not None)
    st.title("🕮 Library System ")

    inventory = load_inventory()

    available_books = inventory[inventory["status"] == "Available"]
    borrowed_books = inventory[inventory["status"] == "Borrowed"].copy()

    # -------------------------------
    # BORROWED BOOK ALERTS
    # -------------------------------

    if not borrowed_books.empty:

        # Convert borrowed date to datetime
        borrowed_books["Date_borrowed"] = pd.to_datetime(
            borrowed_books["Date_borrowed"],
            errors="coerce"
        )

        # Calculate due date (14 days) due date 
        #28-12  ---- 11 January 2027
        borrowed_books["due_date"] = (borrowed_books["Date_borrowed"] + timedelta(days=14) )

        today = pd.Timestamp(date.today())
        warning_date = today + timedelta(days=3)

        # Find overdue books
        overdue_books = borrowed_books[borrowed_books["due_date"] < today]
        # Find books due soon
        due_soon_books = borrowed_books[(borrowed_books["due_date"] > today)  ]
        print(due_soon_books)

        # Overdue alert
        if not overdue_books.empty:

            st.error("⚠️ Overdue Books")

            for _, book in overdue_books.iterrows():
                late_days = (today - book["due_date"]).days
                print(late_days ,'page Home line 50')

                st.error(
                    f"📕 {book['title']}\n\n"
                    f"📅 Borrowed: {book['Date_borrowed'].date()}\n\n"
                    f"📅 Due: {book['due_date'].date()} \n\n"
                    f"Late by {late_days} days"
                )

        # Due soon alert
        if not due_soon_books.empty:
            st.warning("⏰ Books Due Soon")
            
            for   _, book in due_soon_books.iterrows():
                warn_days = ( book["due_date"]-today).days
                print(warn_days ,'page Home line 50')
                # print(book)
                st.warning(
                    f"📙 {book['title']}\n\n"
                    f"📅 Borrowed: {book['Date_borrowed'].date()}\n\n"
                    f"📅 Due: {book['due_date'].date()}  ({warn_days})  days\n\n"
             
                )

        # No alerts
        if overdue_books.empty and due_soon_books.empty:
            st.success("✅ No overdue books or books due soon!")

    # -------------------------------
    # INVENTORY STATISTICS
    # -------------------------------

    Total, Available, Borrowed = st.columns(3)

    Total.metric("Total Books", len(inventory))
    Available.metric("Available Books", len(available_books))
    Borrowed.metric("Borrowed Books", len(borrowed_books))

    st.divider()

    # -------------------------------
    # AVAILABLE BOOKS
    # -------------------------------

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
                        st.image(url, width=150)

                with col2:

                    st.subheader(book["title"])

                    st.write(f"**Author:** {book['author_name']}")
                    st.write(f"**ISBN:** {book['isbn']}")
                    st.write(f"**Genre:** {format_genre(book['genre'])}")

                    st.success("Available")


Home()