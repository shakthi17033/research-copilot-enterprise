
from langgraph.graph import StateGraph
from app.agents.intake_agent import intake_agent
from app.agents.retrieval_agent import retrieval_agent
from app.agents.summarization_agent import summarization_agent
from app.agents.gap_agent import gap_agent
from app.agents.citation_agent import citation_agent

def build_graph():
    workflow = StateGraph(dict)

    workflow.add_node("intake", intake_agent)
    workflow.add_node("retrieve", retrieval_agent)
    workflow.add_node("summarize", summarization_agent)
    workflow.add_node("gap", gap_agent)
    workflow.add_node("citation", citation_agent)

    workflow.set_entry_point("intake")
    workflow.add_edge("intake", "retrieve")
    workflow.add_edge("retrieve", "summarize")
    workflow.add_edge("summarize", "gap")
    workflow.add_edge("gap", "citation")

    workflow.set_finish_point("citation")
    return workflow.compile()
