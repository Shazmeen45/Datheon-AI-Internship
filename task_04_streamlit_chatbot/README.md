# Task 04: Interactive AI Chatbot with Streamlit

## Project Overview

This project is an interactive AI chatbot built using Python, Streamlit, LangChain, and Ollama. It allows users to communicate with a locally running Large Language Model (LLM) through a simple web interface.

The chatbot maintains conversation history during the session and generates responses in a streaming format.

## Features

- Interactive chat interface using Streamlit
- Local AI model integration with Ollama
- LangChain-based conversation handling
- Streaming AI responses
- Conversation history using Streamlit session state
- Clear Chat functionality
- No paid API key required

## Technologies Used

- Python
- Streamlit
- LangChain
- LangChain Ollama
- Ollama
- Llama 3.2 (1B)

## Project Structure

```text
task_04_streamlit_chatbot/
│
├── src/
│   └── app.py
│
└── README.md
```

## How It Works

1. Streamlit creates the chatbot web interface.
2. Ollama loads the locally installed Llama 3.2 (1B) model.
3. LangChain sends conversation messages to the model.
4. The model generates responses, which are displayed as a stream.
5. Streamlit session state stores conversation history.
6. The Clear Chat button resets the conversation.

## Installation and Setup

### 1. Install Dependencies

From the project root directory, run:

```bash
python -m pip install -r requirements.txt
```

### 2. Install and Run Ollama

Install Ollama and download the model:

```bash
ollama pull llama3.2:1b
```

Make sure Ollama is running.

### 3. Run the Application

From the project root directory, execute:

```bash
python -m streamlit run task_04_streamlit_chatbot/src/app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## Example Interaction

**User:** What is Artificial Intelligence?

**AI Chatbot:** Artificial Intelligence is a technology that enables machines to perform tasks that normally require human intelligence.

**User:** My name is Shazmeen.

**AI Chatbot:** Nice to meet you, Shazmeen!

**User:** What is my name?

**AI Chatbot:** Your name is Shazmeen.

## Learning Outcomes

- Building interactive AI applications with Streamlit
- Integrating local LLMs using Ollama
- Using LangChain for AI conversations
- Managing chat history with session state
- Implementing streaming responses
- Developing applications without paid API services

## Author

Shazmeen Irshad