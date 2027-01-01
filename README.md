# PDF-Based Question Answering System Using RAG

## Project Overview

This project is a Retrieval-Augmented Generation (RAG) based question-answering system that allows users to ask questions from a PDF document.

It retrieves relevant information from the uploaded PDF and uses the Llama 3.2 language model through Ollama to generate answers based only on the document content.

## Technologies Used

- Python
- LangChain
- Ollama
- Llama 3.2
- Vector Database
- Hugging Face Embeddings
- VS Code

## Key Features

- Loads and reads PDF documents.
- Splits PDF content into smaller text chunks.
- Generates embeddings for document content.
- Stores document embeddings in a vector database.
- Retrieves relevant information using similarity search.
- Generates answers using Llama 3.2.
- Rejects questions unrelated to the provided PDF.
- Provides context-based answers.

## Project Structure

```text
Python-RAG-Project/
│
├── data/
│   └── python_programming_guide_for_rag.pdf
│
├── main.py
├── vector_store.py
├── requirements.txt
├── .env
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Ollama

Download Ollama from:

https://ollama.com/

### 4. Download the Llama model

```bash
ollama pull llama3.2
```

### 5. Run the project

```bash
py main.py
```

## How It Works

1. The system loads the PDF document.
2. The document is divided into smaller chunks.
3. Embeddings are generated and stored in a vector database.
4. The user enters a question.
5. Similarity search retrieves relevant document sections.
6. Retrieved context is passed to the Llama 3.2 model.
7. The model generates an answer using the provided context.
8. Unrelated questions are rejected.

## Sample Execution

**Question:**

What is a Python function?

**Answer:**

A Python function is a reusable block of code. It is defined with the `def` keyword.

**Unrelated Question:**

Who invented the telephone?

**Output:**

Sorry, this question is not related to the provided PDF.

## Project Outcome

Successfully developed a PDF-based question-answering system using Retrieval-Augmented Generation (RAG), LangChain, and Llama 3.2. The system retrieves relevant document information and generates context-based answers while rejecting unrelated questions.

## Future Enhancements

- Support multiple PDF documents.
- Develop a user-friendly web interface.
- Improve document retrieval accuracy.
- Add chat history and conversational memory.