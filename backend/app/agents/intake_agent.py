
def intake_agent(state):
    query = state.get("query", "")
    return {
        "query": query,
        "refined_query": query.strip(),
        "intent": "literature_review"
    }
