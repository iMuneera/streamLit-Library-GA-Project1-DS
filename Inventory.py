import streamlit as st
from Functions.inventory_functions import load_inventory,update_book_status

def Inventory():
    st.title("📚 My Inventory")

    inventory = load_inventory()

    if inventory.empty:

        st.info("Your inventory is empty.")

    else:

        status_filter = st.selectbox(
            "Filter by status",
            ["All", "Available", "Borrowed"]
        )

        if status_filter == "All":

            filtered_inventory = inventory

        else:

            filtered_inventory = inventory[
                inventory["status"] == status_filter
            ]

        st.dataframe(
            filtered_inventory,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("Update Book Status")

        if filtered_inventory.empty:

            st.info("No books match this filter.")

        else:

            book_options = {
                f"{index} | {row['title']} | ISBN: {row['isbn']}": index
                for index, row in filtered_inventory.iterrows()
            }

            selected_book = st.selectbox(
                "Select Book",
                list(book_options.keys())
            )

            selected_index = book_options[selected_book]

            current_status = inventory.loc[
                selected_index,
                "status"
            ]

            status = st.selectbox(
                "Book Status",
                ["Available", "Borrowed"],
                index=(
                    1 if current_status == "Borrowed" else 0
                )
            )

            if st.button(
                "Update Status",
                type="primary"
            ):

                update_book_status(
                    selected_index,
                    status
                )

                st.success(
                    "Book status updated successfully!"
                )

                st.rerun()
