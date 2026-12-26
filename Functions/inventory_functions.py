
import pandas as pd
from pathlib import Path
from datetime import date


# ----------------------------------
# INVENTORY FUNCTIONS
# ----------------------------------
BASE_DIR = Path(__file__).resolve().parent
CSV_PATH = BASE_DIR / "data" / "inventory.csv"
COLUMNS = [
    "title",
    "author_name",
    "genre",
    "isbn",
    "cover_i",
    "status",
    "year_published",
    "Date_borrowed",
    "language"
]



def load_inventory():

    CSV_PATH.parent.mkdir(parents=True, exist_ok=True)

    if CSV_PATH.exists():

        inventory = pd.read_csv(
            CSV_PATH,
            dtype=str
        ).fillna("")

        # Handle existing CSV files
        if "year" in inventory.columns:
            if "year_published" not in inventory.columns:
                inventory = inventory.rename(
                    columns={"year": "year_published"}
                )
            else:
                inventory["year_published"] = (
                    inventory["year_published"].mask(
                        inventory["year_published"] == "",
                        inventory["year"]
                    )
                )
                inventory = inventory.drop(columns=["year"])

        for column in COLUMNS:
            if column not in inventory.columns:
                inventory[column] = ""

        return inventory[COLUMNS]

    return pd.DataFrame(columns=COLUMNS)



def save_inventory(inventory):

    CSV_PATH.parent.mkdir(parents=True, exist_ok=True)

    inventory.to_csv(
        CSV_PATH,
        index=False
    )



def add_to_inventory(book):

    inventory = load_inventory()

    isbn = str(book.get("isbn", "")).strip()

    # Check duplicate ISBN
    if isbn and isbn in inventory["isbn"].values:
        return False

    new_book = {
        "title": book.get("title", ""),
        "author_name": book.get("author_name", ""),
        "genre": book.get("genre", ""),
        "isbn": isbn,
        "cover_i": book.get("cover_i", ""),
        "status": "Available",
        "year_published": book.get("year_published", ""),
        "Date_borrowed": "",
        "language": book.get("language", "")
    }

    inventory = pd.concat(
        [inventory, pd.DataFrame([new_book])],
        ignore_index=True
    )

    save_inventory(inventory)

    return True


def update_book_status(row_index, status):

    inventory = load_inventory()

    if row_index not in inventory.index:
        return

    inventory.loc[row_index, "status"] = status

    if status == "Borrowed":
        inventory.loc[ row_index, "Date_borrowed"] = date.today().isoformat()

    else:
        inventory.loc[row_index,"Date_borrowed"] = ""

    save_inventory(inventory)

