import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage


# Page Configuration
st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Application Title
st.title("🤖 AI Chatbot")
st.caption("Powered by Python, LangChain and Ollama")

# Load Local AI Model
@st.cache_resource
def load_model():
    return ChatOllama(
        model="llama3.2:1b",
        temperature=0.7
    )


llm = load_model()

# Initialize Chat History
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Sidebar
with st.sidebar:
    st.header("Chat Settings")

    if st.button("Clear Chat"):
        st.session_state.chat_history = []
        st.rerun()

# Display Previous Messages
for message in st.session_state.chat_history:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Save User Message
    st.session_state.chat_history.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.markdown(user_input)

    # Prepare Conversation Messages
    messages = [
        SystemMessage(
            content="You are a helpful AI assistant. Give clear and simple answers."
        )
    ]

    for message in st.session_state.chat_history:

        if message["role"] == "user":
            messages.append(HumanMessage(content=message["content"]))

        else:
            messages.append(AIMessage(content=message["content"]))

    # Generate AI Response
    with st.chat_message("assistant"):

        try:
            response = st.write_stream(
                chunk.content
                for chunk in llm.stream(messages)
                if chunk.content
            )

            st.session_state.chat_history.append({
                "role": "assistant",
                "content": response
            })

        except Exception as error:
            st.error(f"Error: {error}")
