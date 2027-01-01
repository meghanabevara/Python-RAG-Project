
from document_loader import load_pdf
from langchain_text_splitters import RecursiveCharacterTextSplitter

pdf_path = "data/python_programming_guide_for_rag.pdf"

documents = load_pdf(pdf_path)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = text_splitter.split_documents(documents)

print("Text splitting successful!")
print("Total chunks:", len(chunks))

print("\nFirst chunk:")
print(chunks[0].page_content)
