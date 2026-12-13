
import streamlit as st

from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_core.messages import (
    AIMessage,
    HumanMessage,
    SystemMessage
)

load_dotenv()

# Mistral LLM
llm = ChatMistralAI(
    model="mistral-large-latest",
    temperature=0
)

# Streamlit page
st.set_page_config(
    page_title="Mistral AI Chat",
    page_icon="🤖"
)

st.title("🤖 Mistral AI Chatbot")
st.caption("Chat with your funny AI assistant!")

# Initialize messages
if "messages" not in st.session_state:
    st.session_state.messages = [
        SystemMessage(content="You are a funny AI agent")
    ]

# Display previous messages
for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)

    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant"):
            st.write(msg.content)

# Chat input
prompt = st.chat_input("Type your message...")

if prompt:

    # Add user message
    st.session_state.messages.append(
        HumanMessage(content=prompt)
    )

    with st.chat_message("user"):
        st.write(prompt)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("AI is thinking..."):

            response = llm.invoke(
                st.session_state.messages
            )

            st.write(response.content)

    # Save AI response
    st.session_state.messages.append(
        AIMessage(content=response.content)
    )
