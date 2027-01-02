from pyexpat.errors import messages

import streamlit as st

from Functions.Api_calls import (AI_Librarian_API)
def AI_Librarian():

    st.set_page_config(
        page_title="AI Librarian",
        page_icon="📚",
        layout="centered"
    )

    st.markdown(
        """
        <style>
        .block-container {
            max-width: 860px;
            padding-top: 2rem;
        }
        [data-testid="stChatMessage"] {
            border-radius: 14px;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Initialize chat history
    if "chats" not in st.session_state:
        st.session_state.chats = {}

    if "current_chat" not in st.session_state:
        st.session_state.current_chat = 0

    if "chat_counter" not in st.session_state:
        st.session_state.chat_counter = 0

    # Create first chat
    if not st.session_state.chats:
        st.session_state.chats[0] = []

    # Sidebar
    with st.sidebar:

        st.title("📚 AI Librarian")
        st.caption("Find your next great read.")

        # New chat button
        if st.button("＋ New chat", use_container_width=True):

            st.session_state.chat_counter += 1

            new_id = st.session_state.chat_counter

            st.session_state.chats[new_id] = []

            st.session_state.current_chat = new_id

            st.rerun()


        st.subheader("Previous Chats")

        # Display saved conversations
        for chat_id, messages in reversed(
            list(st.session_state.chats.items())
        ):

            if messages:
                title = messages[0]["content"][:30]
            else:
                title = "New Chat"

            if st.button(
                f"💬 {title}",
                key=f"chat_{chat_id}",
                use_container_width=True
            ):

                st.session_state.current_chat = chat_id

                st.rerun()

        st.divider()

        st.caption(
            "Try asking for a mystery with a clever detective, "
            "a cozy weekend read, or books like one you've enjoyed."
        )

    # Current conversation
    messages = st.session_state.chats[
        st.session_state.current_chat
    ]

    st.title("Chat with your AI librarian")

    st.write(
        "Share what you like to read and "
        "I'll help you explore your options."
    )

    # Welcome message
    if not messages:

        with st.chat_message("assistant"):

            st.markdown(
                "Hello! 👋 Tell me about a genre, author, "
                "or book you love, and what you're "
                "in the mood to read next."
            )

    # Display conversation
    for message in messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

   # User input
    if prompt := st.chat_input("What would you like to read?"):

    # Save user message
        messages.append({ "role": "user","content": prompt })

        with st.chat_message("user"):
            st.markdown(prompt)

    # Get AI response
        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):
                response = AI_Librarian_API(prompt)

            if response:
                st.markdown(response)

            # Save AI response in session state
                messages.append({"role": "assistant","content": response })
            else:
                st.error("AI Librarian could not generate a response.")

AI_Librarian()