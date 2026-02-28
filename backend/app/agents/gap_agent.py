
from langchain.chat_models import ChatOpenAI

llm = ChatOpenAI(model="gpt-4")

def gap_agent(state):
    prompt = f"""
    Based on this summary:
    {state.get('summary', '')}

    Identify research gaps, contradictions, and future directions.
    """
    state["gaps"] = llm.predict(prompt)
    return state
