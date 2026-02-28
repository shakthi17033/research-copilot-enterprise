
from app.rag.vectorstore import get_vectorstore

def retrieval_agent(state):
    retriever = get_vectorstore().as_retriever()
    docs = retriever.get_relevant_documents(state["refined_query"])
    state["documents"] = docs
    return state
