from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
import os

BASE_DIR = os.path.dirname(os.path.dirname(__file__))  
DATA_PATH = os.path.join(BASE_DIR, "data", "yoga_text.md")

def load_document(path=DATA_PATH):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    return [Document(page_content=text)]

def split_document(docs):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )
    chunks = splitter.split_documents(docs)
    print(f"Split {len(docs)} documents into {len(chunks)} chunks")
    return chunks