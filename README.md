# Datheon Python + Generative AI & LangChain Internship

A collection of practical projects developed as part of the **Python + Generative AI & LangChain Internship at Datheon**.

This repository demonstrates hands-on implementation of Retrieval-Augmented Generation (RAG), AI agents, local Large Language Models (LLMs), and interactive AI applications using Python and LangChain.

## 🚀 Projects Completed

### Task 02 — Document Q&A Assistant (RAG)

Built a Retrieval-Augmented Generation pipeline that allows users to ask questions about document content.

**Features:**

- Load PDF and TXT documents.
- Split documents into smaller text chunks.
- Generate embeddings using Hugging Face Sentence Transformers.
- Store and retrieve document embeddings using ChromaDB.
- Generate context-based answers using Ollama.
- Display document sources and page references.

**Technologies:** Python, LangChain, ChromaDB, Hugging Face Embeddings, Ollama, Llama 3.2 (1B).

### Task 03 — Multi-Tool AI Agent

Developed an AI agent capable of selecting and using tools to perform different tasks.

**Features:**

- Calculator tool for mathematical operations.
- File Reader tool for reading local text files.
- Web Search tool for retrieving online information.
- LangChain agent integration.
- Tool execution and result handling.

**Technologies:** Python, LangChain, Ollama, DuckDuckGo Search.

### Task 04 — Multi-Mode AI Chatbot

Developed an interactive chatbot application using Streamlit with three operating modes.

**Features:**

- General AI Chat for conversational interactions.
- Document Q&A (RAG) for document-based questions.
- AI Agent for calculator, file reading, and web search tasks.
- Chat history management.
- Streaming responses in General AI Chat.
- Local LLM integration using Ollama.

**Technologies:** Python, Streamlit, LangChain, ChromaDB, Hugging Face Embeddings, Ollama.

## 🛠️ Technologies & Tools

- Python
- LangChain
- Generative AI
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)
- AI Agents and Tool Calling
- Ollama
- Llama 3.2 (1B)
- Streamlit
- ChromaDB
- Hugging Face Sentence Transformers
- DuckDuckGo Search
- Git and GitHub

## 📁 Repository Structure

```text
Datheon_Python_Generative_AI_LangChain_Internship/
│
├── task_02_rag_assistant/
│   ├── data/
│   ├── src/
│   └── README.md
│
├── task_03_ai_agent/
│   ├── data/
│   ├── src/
│   └── README.md
│
├── task_04_streamlit_chatbot/
│   ├── data/
│   ├── src/
│   └── README.md
│
├── requirements.txt
├── .gitignore
├── README.md
└── test_llm

```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Shazmeen45/Datheon_Python_Generative_AI_LangChain_Internship.git
cd Datheon_Python_Generative_AI_LangChain_Internship
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Install and run Ollama

Install Ollama, then download the model:

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running before executing the projects.

## ▶️ Run the Projects

**Task 02 — RAG Assistant**

```bash
python task_02_rag_assistant/src/rag_pipeline.py
```

**Task 03 — AI Agent**

```bash
python task_03_ai_agent/src/main.py
```

**Task 04 — Streamlit Chatbot**

```bash
python -m streamlit run task_04_streamlit_chatbot/src/app.py
```

## 📚 Key Learning Outcomes

- Understanding Generative AI and Large Language Models.
- Building document-based question-answering systems.
- Implementing embeddings and vector databases.
- Developing AI agents with tool-calling capabilities.
- Integrating local LLMs using Ollama.
- Creating interactive AI applications with Streamlit.
- Managing Python projects using Git and GitHub.

## 👩‍💻 Author

**Shazmeen Irshad**

GitHub: [@Shazmeen45](https://github.com/Shazmeen45)

---

**Internship:** Python + Generative AI & LangChain
**Organization:** Datheon

*Built as part of a hands-on internship learning journey.*
