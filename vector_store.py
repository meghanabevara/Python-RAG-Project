from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings


# Create vector database
def create_vector_store(chunks):

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.from_documents(
        chunks,
        embeddings
    )

    # Save vector database locally
    vector_store.save_local("faiss_index")

    print("Vector store created successfully!")

    return vector_store


# Load vector database
def load_vector_store():

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_store = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store