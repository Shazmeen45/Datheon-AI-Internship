# Task 04: Multi-Mode AI Chatbot

A multi-mode AI chatbot built using Python, Streamlit, LangChain, and Ollama. The application provides three modes: General AI Chat, Document Question Answering (RAG), and AI Agent.

## Features

### 1. General AI Chat
- Conversational AI assistant.
- Maintains chat history during the session.
- Uses a locally running Ollama language model.
- Streams responses in the chat interface.

### 2. Document Q&A (RAG)
- Retrieves relevant information from documents.
- Uses text embeddings and a Chroma vector database.
- Generates answers using retrieved document context.
- Displays source information with answers.
- Uses a local Ollama model.

### 3. AI Agent
- Uses LangChain Agent functionality.
- Calculator tool for mathematical operations.
- File Reader tool for reading local text files.
- Web Search tool for retrieving online information.
- Returns tool results and available source links.

## Technologies Used

- Python
- Streamlit
- LangChain
- LangChain Ollama
- Ollama
- Llama 3.2 (1B)
- ChromaDB
- Hugging Face Sentence Transformers
- DuckDuckGo Search

## Project Structure

```text
task_04_streamlit_chatbot/
│
├── data/
│
├── src/
│   └── app.py
│
└── README.md
```

The application also uses shared components from:

- `task_02_rag_assistant/` — document loading and text splitting.
- `task_03_ai_agent/` — AI agent and its tools.

## Requirements

- Python 3.13
- Ollama
- Llama 3.2 (1B)
- Required Python packages from the root `requirements.txt`.

## Installation

###