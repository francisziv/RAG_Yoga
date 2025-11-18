from dotenv import load_dotenv
load_dotenv()

from langchain_community.vectorstores import Chroma
from langchain_openai.embeddings import OpenAIEmbeddings
from split_text import load_document, split_document

def build_vector_db():
    docs = load_document()
    chunks = split_document(docs)
    embeddings = OpenAIEmbeddings()

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="../db"
    )

    db.persist()
    print("Vector database created and persisted")

if __name__ == "__main__":
    build_vector_db()