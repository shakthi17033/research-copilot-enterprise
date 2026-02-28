
import json

def citation_agent(state):
    with open("app/data/journal_rankings.json") as f:
        journals = json.load(f)
    state["recommended_journals"] = journals
    return state
