import streamlit as st
import requests
import ast
from transformers import pipeline
from Functions.inventory_functions import load_inventory
import re
# ----------------------------------
# SEARCH BOOKS API
# ----------------------------------

@st.cache_data(ttl=3600)
def search_books(query, search_by):

    print(f"Searching for books by {search_by}: {query}")

    params = {
        "limit": 10,
        "fields": ("title,author_name,cover_i,isbn,""language,subject,first_publish_year")
    }

    params[search_by.lower()] = query

    try:
        response = requests.get(
            "https://openlibrary.org/search.json",
            params=params,
            timeout=10
        )

        response.raise_for_status()

        books = response.json().get("docs", [])

        if not books:
            st.warning("No books found. Try a different search.")
            return []

        return books

    except requests.exceptions.Timeout:
        st.error("⏱️ The book search took too long. Please try again.")

    except requests.exceptions.ConnectionError:
        st.error("❌ Cannot connect to Open Library. Check your internet connection.")

    except requests.exceptions.HTTPError:
        st.error("❌ Open Library is currently unavailable. Please try again.")

    except requests.exceptions.RequestException:
        st.error("❌ Something went wrong while searching for books.")

    except ValueError:
        st.error("❌ Open Library returned an invalid response.")

    return []


# ----------------------------------
# GET FIRST VALUE --Author name may be a list, so we take the first value
# ----------------------------------

def get_first(value, default=""):

    if isinstance(value, list):
        return value[0] if value else default

    return value if value is not None else default


# ----------------------------------
# FORMAT GENRE genre may be a list, so we join the values into a string
# ----------------------------------

def format_genre(value):

    if isinstance(value, list):
        return ", ".join(str(item) for item in value)

    if not value:
        return ""

    if isinstance(value, str) and value.startswith("["):

        try:
            parsed = ast.literal_eval(value)

            if isinstance(parsed, list):
                return ", ".join(str(item) for item in parsed)

        except (ValueError, SyntaxError):
            pass

    return str(value)


# ----------------------------------
# BOOK COVER URL
# ----------------------------------

def cover_url(cover_i):

    if cover_i is None or str(cover_i).strip() == "":
        return None

    return (
        f"https://covers.openlibrary.org/b/id/"
        f"{cover_i}-M.jpg"
    )


# ----------------------------------
# AI LIBRARIAN
# ----------------------------------

@st.cache_resource(show_spinner="Loading AI Librarian...")
def load_ai_model():

    generator = pipeline( "text-generation",model="Qwen/Qwen2.5-0.5B-Instruct", device="cpu")
    return generator


def AI_Librarian_API(prompt):

    try:
        # 1. Load inventory
        inventory = load_inventory().copy()

        # 2. Keep ONLY available books
        available_books = inventory[
            inventory["status"].fillna("").str.strip().str.lower()
            == "available"
        ]

        if available_books.empty:
            return "📚 Sorry, there are no available books in your library."

        # 3. Prepare available books for the AI
        books = []

        for index, book in available_books.iterrows():

            book_info = (
                f"Title: {book['title']}\n"
                f"Author: {book['author_name']}\n"
                f"Genre: {book['genre']}\n"
                f"Status: Available\n"
            )

            books.append(book_info)

        inventory_text = "\n---\n".join(books)

        # 4. Load AI model
        generator = load_ai_model()

        # 5. Give AI strict instructions
        messages = [
            {
                "role": "system",
                "content": (
                    "You are an AI Librarian for a private library.\n\n"

                    "IMPORTANT RULES:\n"

                    "1. You can ONLY recommend books from the "
                    "AVAILABLE LIBRARY INVENTORY provided below.\n"

                    "2. NEVER recommend books outside the inventory.\n"

                    "3. NEVER recommend borrowed books.\n"

                    "4. NEVER invent book titles, authors, or genres.\n"

                    "5. Recommend books that best match the user's request.\n"

                    "6. If no suitable book exists, explain that "
                    "there are no matching books available.\n"
                    "7. Provide a brief summary of each recommended book.\n"

                    "8. Explain briefly why each book is recommended.\n"

                    "9. Always include the book title and author.\n"

                    "10. Do not change the book information.\n"

                    "11. Only use the inventory provided. "
                    "Do not use your general knowledge to recommend books.\n"
                    "you must use exactly 200 tokens to respond.\n"
                )
            },
            {
                "role": "user",
                "content": (
                    f"AVAILABLE LIBRARY INVENTORY:\n\n"
                    f"{inventory_text}\n\n"

                    f"USER REQUEST:\n{prompt}\n\n"

                    "Recommend suitable books ONLY from the "
                    "available inventory above."
                )
            }
        ]

        # 6. Generate AI response
        response = generator(
            messages,
            max_new_tokens=200,
            do_sample=False
        )

        ai_response = response[0]["generated_text"][-1]["content"]

        return ai_response

    except Exception as e:
        st.error(f"❌ AI Librarian error: {e}")
        return None
