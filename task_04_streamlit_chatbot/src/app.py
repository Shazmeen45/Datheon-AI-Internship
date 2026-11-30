
import sys
from pathlib import Path

import streamlit as st

from langchain_ollama import ChatOllama
from langchain_core.messages import (
    HumanMessage,
    AIMessage,
    SystemMessage
)
from langchain_core.prompts import ChatPromptTemplate

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings


# ==========================================
# 1. PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parents[2]

TASK_02_SRC = PROJECT_ROOT / "task_02_rag_assistant" / "src"
TASK_02_DATA = PROJECT_ROOT / "task_02_rag_assistant" / "data"

TASK_04_DATA = PROJECT_ROOT / "task_04_streamlit_chatbot" / "data"

TASK_04_DATA.mkdir(parents=True, exist_ok=True)

# Add project directories to Python import path
sys.path.insert(0, str(PROJECT_ROOT))
sys.path.insert(0, str(TASK_02_SRC))

# Import existing Task 02 document functions
from document_loader import load_document
from text_splitter import split_text


# ==========================================
# 2. STREAMLIT PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Datheon AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 AI Chatbot")
st.caption(
    "Powered by Python, LangChain, Ollama and Streamlit"
)


# ==========================================
# 3. LOAD GENERAL AI MODEL
# ==========================================

@st.cache_resource
def load_model():

    return ChatOllama(
        model="llama3.2:1b",
        temperature=0.7
    )


# ==========================================
# 4. LOAD RAG RESOURCES
# ==========================================

@st.cache_resource
def load_rag_resources():

    # Load local embedding model
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Separate ChromaDB for Task 04
    db_path = TASK_04_DATA / "chroma_db"

    vector_store = Chroma(
        collection_name="task04_documents",
        embedding_function=embeddings,
        persist_directory=str(db_path)
    )

    # Build the vector database only if it is empty
    if vector_store._collection.count() == 0:

        document_path = TASK_02_DATA / "sample.txt"

        documents = load_document(document_path)

        chunks = split_text(documents)

        vector_store.add_documents(chunks)

    # Load local LLM for RAG
    rag_llm = ChatOllama(
        model="llama3.2:1b",
        temperature=0,
        num_predict=200
    )

    # RAG prompt
    rag_prompt = ChatPromptTemplate.from_template(
        """
You are a document question-answering assistant.

Answer using ONLY the provided document context.

CONTEXT:
{context}

QUESTION:
{question}

INSTRUCTIONS:
- Answer the exact question.
- Use only the supplied context.
- Explain in simple English.
- Do not invent information.
- If the answer is missing, say that
  the document does not provide it.

ANSWER:
"""
    )

    return vector_store, rag_llm, rag_prompt


# ==========================================
# 5. RAG QUESTION FUNCTION
# ==========================================

def ask_rag_question(
    vector_store,
    rag_llm,
    rag_prompt,
    question
):

    # Retrieve relevant document chunks
    documents = vector_store.similarity_search(
        question,
        k=5
    )

    if not documents:

        return "No relevant document information found."

    # Prepare document context
    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    # Prepare prompt
    messages = rag_prompt.format_messages(
        context=context,
        question=question
    )

    # Generate answer
    response = rag_llm.invoke(messages)

    answer = response.content

    # Collect source references
    sources = set()

    for document in documents:

        source = document.metadata.get(
            "source",
            "Unknown source"
        )

        page = document.metadata.get("page")

        if page is not None:

            citation = f"{source}, Page {page + 1}"

        else:

            citation = source

        sources.add(citation)

    # Add sources to answer
    answer += "\n\n**Sources:**\n"

    for source in sorted(sources):

        answer += f"- {source}\n"

    return answer


# ==========================================
# 6. LOAD TASK 03 AI AGENT
# ==========================================

@st.cache_resource
def load_ai_agent():

    from task_03_ai_agent.src.agent import get_agent_response

    return get_agent_response


# ==========================================
# 7. INITIALIZE CHAT HISTORIES
# ==========================================

CHAT_MODES = [
    "General AI Chat",
    "Document Q&A (RAG)",
    "AI Agent"
]

if "chat_histories" not in st.session_state:

    # Preserve old General AI Chat history if present
    old_history = st.session_state.get(
        "chat_history",
        []
    )

    st.session_state.chat_histories = {
        "General AI Chat": old_history,
        "Document Q&A (RAG)": [],
        "AI Agent": []
    }


# ==========================================
# 8. SIDEBAR SETTINGS
# ==========================================

with st.sidebar:

    st.header("⚙️ Chat Settings")

    mode = st.selectbox(
        "Choose Chat Mode",
        CHAT_MODES
    )

    st.divider()

    if mode == "General AI Chat":

        st.caption("Chat with the local Llama AI model.")

    elif mode == "Document Q&A (RAG)":

        st.caption(
            "Ask questions about Task 02 sample.txt."
        )

    else:

        st.caption(
            "Use Calculator, File Reader and Web Search tools."
        )

    if st.button("🧹 Clear Chat", use_container_width=True):

        st.session_state.chat_histories[mode] = []

        st.rerun()


# ==========================================
# 9. GET ACTIVE CHAT HISTORY
# ==========================================

chat_history = st.session_state.chat_histories[mode]


# ==========================================
# 10. DISPLAY PREVIOUS MESSAGES
# ==========================================

for message in chat_history:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# ==========================================
# 11. USER INPUT
# ==========================================

user_input = st.chat_input(
    "Ask me anything..."
)


# ==========================================
# 12. GENERATE AI RESPONSE
# ==========================================

if user_input:

    # Save user message
    chat_history.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):

        st.markdown(user_input)

    # Generate assistant response
    with st.chat_message("assistant"):

        try:

            # ----------------------------------
            # MODE 1: GENERAL AI CHAT
            # ----------------------------------

            if mode == "General AI Chat":

                messages = [
                    SystemMessage(
                        content=(
                            "You are a helpful AI assistant. "
                            "Give clear and simple answers."
                        )
                    )
                ]

                for message in chat_history:

                    if message["role"] == "user":

                        messages.append(
                            HumanMessage(
                                content=message["content"]
                            )
                        )

                    else:

                        messages.append(
                            AIMessage(
                                content=message["content"]
                            )
                        )

                llm = load_model()

                answer = st.write_stream(
                    chunk.content
                    for chunk in llm.stream(messages)
                    if chunk.content
                )

            # ----------------------------------
            # MODE 2: DOCUMENT Q&A (RAG)
            # ----------------------------------

            elif mode == "Document Q&A (RAG)":

                with st.spinner(
                    "Searching document and generating answer..."
                ):

                    vector_store, rag_llm, rag_prompt = (
                        load_rag_resources()
                    )

                    answer = ask_rag_question(
                        vector_store,
                        rag_llm,
                        rag_prompt,
                        user_input
                    )

                st.markdown(answer)

            # ----------------------------------
            # MODE 3: MULTI-TOOL AI AGENT
            # ----------------------------------

            elif mode == "AI Agent":

                with st.spinner(
                    "AI Agent is using its tools..."
                ):

                    agent_function = load_ai_agent()

                    answer = agent_function(user_input)

                st.markdown(answer)

            # Save assistant response
            chat_history.append({
                "role": "assistant",
                "content": answer
            })

        except Exception as error:

            st.error(
                f"Something went wrong: {error}"
            )
