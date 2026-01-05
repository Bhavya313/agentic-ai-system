from fastapi import FastAPI
from graph import agentic_graph

app = FastAPI(
    title="Agentic AI System",
    description="Multi-agent autonomous AI using LangGraph",
    version="1.0"
)

@app.get("/")
def health_check():
    return {"status": "Agentic AI system running"}

@app.post("/run")
def run_agent(task: str):
    initial_state = {
        "task": task,
        "plan": "",
        "research": "",
        "analysis": "",
        "report": ""
    }

    final_state = agentic_graph.invoke(initial_state)

    return {
        "task": task,
        "plan": final_state["plan"],
        "report": final_state["report"]
    }
