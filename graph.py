from typing import TypedDict
from langgraph.graph import StateGraph, END

# -------------------------
# 1. SHARED STATE
# -------------------------
class AgentState(TypedDict):
    task: str
    plan: str
    research: str
    analysis: str
    report: str


# -------------------------
# 2. NODE FUNCTIONS
# -------------------------
from agents.planner import planner_agent
from agents.analyst import analyst_agent
from agents.writer import writer_agent


def planner_node(state: AgentState):
    return {
        "plan": planner_agent(state["task"])
    }


def research_node(state: AgentState):
    return {
        "research": f"Mock research data based on plan: {state['plan']}"
    }


def analyst_node(state: AgentState):
    return {
        "analysis": analyst_agent(state["research"])
    }


def writer_node(state: AgentState):
    return {
        "report": writer_agent(state["analysis"])
    }


# -------------------------
# 3. BUILD GRAPH
# -------------------------
graph = StateGraph(AgentState)

graph.add_node("planner", planner_node)
graph.add_node("researcher", research_node)
graph.add_node("analyst", analyst_node)
graph.add_node("writer", writer_node)

graph.set_entry_point("planner")

graph.add_edge("planner", "researcher")
graph.add_edge("researcher", "analyst")
graph.add_edge("analyst", "writer")
graph.add_edge("writer", END)

agentic_graph = graph.compile()

def safe_node(fn, retries=2):
    def wrapper(state):
        for attempt in range(retries):
            try:
                return fn(state)
            except Exception as e:
                if attempt == retries - 1:
                    raise e
    return wrapper
