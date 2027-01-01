
from langchain_community.document_loaders import PyPDFLoader

def load_pdf(file_path):
    loader = PyPDFLoader(file_path)
    documents = loader.load()
    return documents

if __name__ == "__main__":
    pdf_path = "data/python_programming_guide_for_rag.pdf"

    documents = load_pdf(pdf_path)

    print("PDF loaded successfully!")
    print("Total pages:", len(documents))

    print("\nFirst page content:")
    print(documents[0].page_content[:1000])
