
from fastapi import APIRouter
from app.agents.orchestrator import build_graph

router = APIRouter()
graph = build_graph()

@router.post("/chat")
def chat(data: dict):
    result = graph.invoke({"query": data["message"]})
    return {"response": result}
