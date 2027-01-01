import streamlit as st
import requests
import ast
from transformers import pipeline


# ----------------------------------
# SEARCH BOOKS API
# ----------------------------------

@st.cache_data(ttl=3600)
def search_books(query, search_by):
    print(f"Searching for books by {search_by}: {query}")
    params = {
        "limit": 10,
        "fields": (
            "title,author_name,cover_i,isbn,"
            "language,subject,first_publish_year"
        )
    }

    params[search_by.lower()] = query

    response = requests.get(
        "https://openlibrary.org/search.json",
        params=params,
        timeout=10
    )

    response.raise_for_status()

    return response.json().get("docs", [])


# ----------------------------------
# GET FIRST VALUE
# ----------------------------------

def get_first(value, default=""):

    if isinstance(value, list):
        return value[0] if value else default

    return value if value is not None else default


# ----------------------------------
# FORMAT GENRE
# ----------------------------------

def format_genre(value):

    if isinstance(value, list):
        return " ".join(str(item) for item in value)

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

    generator = pipeline(
        "text-generation",
        model="Qwen/Qwen2.5-0.5B-Instruct",
        device="cpu"
    )

    return generator


def AI_Librarian_API(prompt):

    generator = load_ai_model()

    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI Librarian. Recommend books and answer questions about literature."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    response = generator(
        messages,
        max_new_tokens=100,
        do_sample=False
    )

    return response[0]["generated_text"][-1]["content"]