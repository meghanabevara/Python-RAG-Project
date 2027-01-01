from data.document_loader import load_pdf
from vector_store import create_vector_store
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import ChatOllama

# PDF file path
pdf_path = "data/python_programming_guide_for_rag.pdf"

# Load PDF
documents = load_pdf(pdf_path)

# Split documents
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

# Create vector database
vector_store = create_vector_store(chunks)

# Initialize local Llama model
llm = ChatOllama(
    model="llama3.2",
    temperature=0
)

# Create retriever
retriever = vector_store.as_retriever(
    search_kwargs={"k": 3}
)

print("\nRAG system is ready!")

# Ask questions
while True:

    question = input("\nAsk a question (type exit to stop): ")

    if question.lower() == "exit":
        break

      # Retrieve relevant documents
    results = vector_store.similarity_search_with_score(
        question, k=3
    )
    # Check similarity threshold
    if results[0][1] > 1.0:
        print("Sorry, this question is not related to the provided PDF.")
        continue

    print("\nSimilarity scores:")
    for doc, score in results:
        print(score)

    relevant_docs = [doc for doc, score in results]

    context = "\n\n".join(
        doc.page_content for doc in relevant_docs
    )

    # Generate answer
    prompt = f"""
You are a PDF-based question answering assistant.

Answer the question ONLY using the provided context.

Context:
{context}

Question:
{question}

Rules:
1. Use only information from the context.
2. Do not use your general knowledge.
3. Do not add outside information.
4. If the answer is not available in the context,
   reply exactly:
   "Sorry, this information is not available in the provided PDF."

Answer:
"""
    response = llm.invoke(prompt)

    print("\nAnswer:")
    print(response.content)