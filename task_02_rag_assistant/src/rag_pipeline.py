
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate

from document_loader import load_document
from text_splitter import split_text
from vector_store import create_vector_store


# ==========================================
# 1. BUILD RAG PIPELINE
# ==========================================

def build_rag_pipeline(document_name="sample.txt"):
    """
    Load a document, split it into chunks,
    create a vector database and initialize
    the local LLM and RAG prompt.
    """

    # Get Task 02 data directory
    data_path = (
        Path(__file__).resolve().parents[1]
        / "data"
        / document_name
    )

    # 1. Load document
    print("\nLoading document...")

    documents = load_document(data_path)

    # 2. Split document into chunks
    print("Splitting document...")

    chunks = split_text(documents)

    print(f"Total chunks created: {len(chunks)}")

    # 3. Create vector database
    print("Creating vector database...")

    vector_store = create_vector_store(chunks)

    # 4. Initialize local LLM
    print("Initializing local LLM...")

    llm = ChatOllama(
        model="llama3.2:1b",
        temperature=0,
        num_predict=200
    )

    # 5. Create RAG prompt
    prompt = ChatPromptTemplate.from_template(
        """
You are a document question-answering assistant.

Answer the question using ONLY the provided context.

CONTEXT:
{context}

QUESTION:
{question}

INSTRUCTIONS:
- Answer only the exact question asked.
- Use the retrieved context to answer.
- Focus on the main concept in the question.
- Explain relationships between concepts when asked.
- Use 2 to 4 simple sentences.
- Do not include unrelated definitions.
- Do not invent information.
- If the required information is missing from the context,
  clearly say that the document does not provide it.

ANSWER:
"""
    )

    print("RAG pipeline created successfully!")

    return vector_store, llm, prompt


# ==========================================
# 2. ASK QUESTION
# ==========================================

def ask_question(vector_store, llm, prompt, question):
    """
    Retrieve relevant document chunks,
    generate an answer and return the answer
    with source citations.
    """

    # 1. Retrieve relevant chunks
    print("\nSearching documents...")

    documents = vector_store.similarity_search(
        question,
        k=5
    )

    # Handle empty search results
    if not documents:

        message = "No relevant information found in the document."

        print(message)

        return message

    # 2. Prepare context
    context = "\n\n".join(
        document.page_content
        for document in documents
    )

    # 3. Display retrieved context
    print("\n========== RETRIEVED CONTEXT ==========")

    print(context)

    print("=======================================")

    # 4. Generate AI answer
    messages = prompt.format_messages(
        context=context,
        question=question
    )

    print("\nGenerating AI answer...")

    response = llm.invoke(messages)

    answer = str(response.content)

    # 5. Collect source citations
    print("\n========== SOURCES ==========")

    displayed_sources = set()

    sources = []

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

        if citation not in displayed_sources:

            print(f"- {citation}")

            displayed_sources.add(citation)

            sources.append(citation)

    print("==============================")

    # 6. Prepare final answer
    final_answer = answer

    if sources:

        final_answer += "\n\nSources:\n"

        for source in sources:

            final_answer += f"- {source}\n"

    # 7. Return answer for Streamlit or other applications
    return final_answer


# ==========================================
# 3. MAIN PROGRAM
# ==========================================

if __name__ == "__main__":

    # Build RAG pipeline
    vector_store, llm, prompt = build_rag_pipeline(
        "sample.txt"
    )

    # Get user question
    user_question = input(
        "\nEnter your question: "
    )

    # Generate and return answer
    final_answer = ask_question(
        vector_store,
        llm,
        prompt,
        user_question
    )

    # Display final answer
    print("\n========== FINAL ANSWER ==========")

    print(final_answer)

    print("==================================")
