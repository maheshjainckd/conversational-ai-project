import streamlit as st

def initailaize_memory():
    if "messages" not in st.session_state:
        st.session_state.messages = []

def get_messages():
    return st.session_state.messages

def add_user_message(message):
    st.session_state.messages.append(
        {
            "role": "user",
            "content": message
        }
    )

def add_ai_message(message):
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": message
        }
    )

def clear_memory():
    st.session_state.messages = []