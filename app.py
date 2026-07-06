import streamlit as st

from utils.llm import load_llm
from utils.memory import (
    initailaize_memory,
    get_messages,
    add_user_message,
    add_ai_message,
    clear_memory
)
from utils.tokenizer import truncate_messages

# page configuration
st.set_page_config(
    page_title = "Conversational AI Chat",
    layout="centered"
)

st.title("Conversational AI")
st.caption("Your AI Assistant, Built using LangChain + Groq + Streamlit")

# chat memory
initailaize_memory()

# Sidebar
with st.sidebar:
    st.header("Settings")
    if st.button("Reset Chat"):
        clear_memory()
        st.rerun()

# chat history
for message in get_messages():
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# user input
user_input = st.chat_input("Type your message...")

# generate response
if user_input:

    #display user msg
    with st.chat_message("user"):
        st.markdown(user_input)
    add_user_message(user_input)

    #tokenaware truncation
    st.session_state.messages = truncate_messages(
        get_messages()
    )

    #load llm
    llm = load_llm()

    #assistant
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_response = ""

        try:
            #stream response

            for chunk in llm.stream(
                st.session_state.messages
            ):
                if chunk.content:
                    full_response += chunk.content
                    placeholder.markdown(full_response + "!")
                    placeholder.markdown(full_response)

        except Exception as e:
            full_response = f"Error: {e}"
            placeholder.error(full_response)
            add_ai_message(full_response)




    