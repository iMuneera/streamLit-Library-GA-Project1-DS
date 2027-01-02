import streamlit as st
import pandas as pd
from pathlib import Path
from Functions.inventory_functions import (CSV_PATH, load_inventory,update_book_status)


def Inventory():

    CSV_PATH = Path("data/inventory.csv")

    st.title("📚 My Inventory")

    # -----------------------------------
    # Load Inventory
    # -----------------------------------

    inventory = load_inventory()
    if not inventory.empty:

        csv_data = inventory.to_csv(index=False).encode("utf-8-sig")

        st.download_button(label="📥 Export  Inventory", data=csv_data,file_name="inventory.csv", mime="text/csv",type="primary")

    if inventory.empty:

        st.info("Your inventory is empty.")

    else:

        # -----------------------------------
        # Filter Inventory
        # -----------------------------------

        status_filter = st.selectbox("Filter by status",["All", "Available", "Borrowed"])

        if status_filter == "All":
            filtered_inventory = inventory

        else:
            filtered_inventory = inventory[inventory["status"] == status_filter]

        # -----------------------------------
        # Display Inventory-Interactive Tables: 
        # -----------------------------------

        edited_inventory = st.data_editor( filtered_inventory,use_container_width=True,hide_index=True)
        if st.button("💾 Save Changes"):
                edited_inventory.to_csv(CSV_PATH, index=False)
                st.success("Changes saved successfully!")
        st.divider()
        
        # -----------------------------------
        # Update Book Status
        # -----------------------------------

        st.subheader("Update Book Status")

        if filtered_inventory.empty:

            st.info("No books match this filter.")

        else:

            book_options = { f"{index} | {row['title']} | ISBN: {row['isbn']}  | Author: {row['author_name']}": index  
                                for index, row in filtered_inventory.iterrows()}

            selected_book = st.selectbox( "Select Book",list(book_options.keys()))

            selected_index = book_options[selected_book]

            current_status = inventory.loc[selected_index,"status"]

            status = st.selectbox("Book Status", ["Available", "Borrowed"],index=(1 if current_status == "Borrowed" else 0))
            if st.button("Update Status", type="primary"):

                update_book_status( selected_index,status)
                st.rerun()

    # -----------------------------------
    # Upload CSV File
    # -----------------------------------

    st.divider()

    st.subheader("📤 Upload Inventory")

    uploaded_file = st.file_uploader( "Upload your CSV file",type=["csv"])

    if uploaded_file is not None:

        try:

            new_data = pd.read_csv(uploaded_file,dtype=str).fillna("")

            if CSV_PATH.exists():
                expected_columns = set(pd.read_csv(CSV_PATH, dtype=str, nrows=0).columns)
            else:
                expected_columns = set(inventory.columns)

            if set(new_data.columns) != expected_columns:
                st.error("Unable to import CSV: its columns do not match your inventory.")
                return

            st.write("### Preview Uploaded Books")

            st.dataframe( new_data,use_container_width=True,hide_index=True)

            # -----------------------------------
            # Import CSV
            # -----------------------------------

            if st.button("Import Books", type="primary"):
                    
                if CSV_PATH.exists():
                    old_data = pd.read_csv( CSV_PATH,dtype=str).fillna("")

                else:
                    old_data = pd.DataFrame()

                # Combine old and new inventory
                combined = pd.concat([old_data, new_data],ignore_index=True)

                # Remove duplicate rows and print the titles that were removed
                duplicate_titles = combined.loc[combined.duplicated(subset=["title"], keep="first"), "title"]
                removed_titles = duplicate_titles.unique().tolist()
                combined.drop_duplicates(subset=["title"], inplace=True)

                if removed_titles:
                    st.info("Duplicate titles removed: " + ", ".join(removed_titles))

                # Create data folder if needed
                CSV_PATH.parent.mkdir(parents=True,exist_ok=True)
                
                # Save updated inventory
                combined.to_csv(CSV_PATH,index=False)

                st.success("Books imported successfully!")

                st.dataframe(combined,use_container_width=True,hide_index=True)

        except (pd.errors.ParserError, pd.errors.EmptyDataError, UnicodeError) as error:
            st.error(f"Unable to read CSV file: {error}")


Inventory()