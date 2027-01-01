import streamlit as st
import pandas as pd

from datetime import date, timedelta

from Functions.inventory_functions import load_inventory

from Pages.Available_Books import Available_Books
from Pages.Borrowed_Books import Borrowed_Books,Overdue_Alerts,Due_Soon_Alerts


def Home():
    st.title("🕮 Library System")
    
    inventory = load_inventory()
    # Filter books
    available_books = inventory[inventory["status"] == "Available"]
    borrowed_books = inventory[inventory["status"] == "Borrowed"]

    if not borrowed_books.empty:

            # Convert borrowed date
            borrowed_books["Date_borrowed"] = pd.to_datetime(borrowed_books["Date_borrowed"],errors="coerce")

            # Calculate due date (14 days)
            borrowed_books["due_date"] = ( borrowed_books["Date_borrowed"] + timedelta(days=14))

            today = pd.Timestamp(date.today())

            warning_date = today + timedelta(days=3)

            # Find overdue books
            overdue_books = borrowed_books[borrowed_books["due_date"] < today]

            # Find books due within 3 days
            due_soon_books = borrowed_books[ (borrowed_books["due_date"] >= today) &(borrowed_books["due_date"] <= warning_date)]

            # Display alerts
           
            Overdue_Alerts(overdue_books, today)

      
            Due_Soon_Alerts(due_soon_books, today)

            # No alerts
            if overdue_books.empty and due_soon_books.empty:

                st.success("✅ No overdue books or books due soon!")

    # --------------------------------
    # INVENTORY STATISTICS
    # --------------------------------

    st.divider()

    Total, Available, Borrowed = st.columns(3)

    Total.metric("Total Books",len(inventory))

    Available.metric("Available Books",len(available_books))

    Borrowed.metric("Borrowed Books",len(borrowed_books))

    st.divider()

    # --------------------------------
    # AVAILABLE AND BORROWED BOOKS
    # --------------------------------

    available_col, borrowed_col = st.columns(2,gap="large")

    # Left side
    with available_col:
        Available_Books(available_books)

    # Right side
    with borrowed_col:
        Borrowed_Books(borrowed_books)

Home()