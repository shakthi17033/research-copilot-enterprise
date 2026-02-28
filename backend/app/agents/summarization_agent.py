
from langchain.chat_models import ChatOpenAI

llm = ChatOpenAI(model="gpt-4")

def summarization_agent(state):
    context = "\n".join([d.page_content for d in state.get("documents", [])])
    prompt = f"""
    Summarize the research context.
    Extract:
    - Problem
    - Method
    - Results
    - Limitations

    {context}
    """
    state["summary"] = llm.predict(prompt)
    return state
