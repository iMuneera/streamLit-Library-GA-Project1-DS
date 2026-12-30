import streamlit as st
import pandas as pd
import requests
import ast
from pathlib import Path
from datetime import date
import os
from huggingface_hub import InferenceClient
from transformers import pipeline



@st.cache_data(ttl=3600)
def search_books(title=None, isbn=None):

    params = {
        "limit": 10,
        "fields": (
            "title,author_name,cover_i,isbn,"
            "language,subject,first_publish_year"
        )
    }

    if isbn:
        params["isbn"] = isbn
    elif title:
        params["title"] = title
    else:
        return []

    response = requests.get(
        "https://openlibrary.org/search.json",
        params=params,
        timeout=10
    )

    response.raise_for_status()

    return response.json().get("docs", [])


def get_first(value, default=""):

    if isinstance(value, list):
        return value[0] if value else default

    return value if value is not None else default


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


def cover_url(cover_i):

    if cover_i is None or str(cover_i).strip() == "":
        return None

    return (
        f"https://covers.openlibrary.org/b/id/"
        f"{cover_i}-M.jpg"
    )




# Load model
generator = pipeline("text-generation", model="Qwen/Qwen2.5-0.5B-Instruct",device="cpu")

def AI_Librarian_API(prompt):

    messages = [
        { "role": "system", "content": ( "You are a helpful AI Librarian. ""Recommend books and answer questions about literature.") },
        {"role": "user", "content": prompt}
        ]
    
    response = generator(messages,max_new_tokens=200, do_sample=False)

    return response[0]["generated_text"][-1]["content"]