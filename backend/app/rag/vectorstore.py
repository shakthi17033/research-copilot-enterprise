
from langchain.vectorstores import Chroma
from app.rag.embeddings import get_embeddings

def get_vectorstore():
    return Chroma(
        persist_directory="app/rag/vectorstore",
        embedding_function=get_embeddings()
    )
