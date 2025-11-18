import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain_openai.embeddings import OpenAIEmbeddings
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
DB_PATH = os.path.join(BASE_DIR, "db")
embeddings = OpenAIEmbeddings()
db = Chroma(persist_directory=DB_PATH, embedding_function=embeddings)

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

def ask_question(query):
    results = db.similarity_search(query, k=4)
    context = "\n".join([doc.page_content for doc in results])

    messages = [
        SystemMessage(content="You are a helpful assistant that can answer questions based only on the provided context."),
        HumanMessage(content=f"Context:\n{context}\n\nQuestion: {query}")
    ]

    response = llm.invoke(messages)
    return response.content

if __name__ == "__main__":
    question = input("What do you want to ask? ")
    answer = ask_question(question)
    print("\n=== ANSWER ===\n", answer)