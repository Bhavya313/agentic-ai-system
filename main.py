"""from dotenv import load_dotenv
import os

load_dotenv()

print(os.getenv("OPENAI_API_KEY"))"""


"""from dotenv import load_dotenv
load_dotenv()

from agents.researcher import research_agent

response = research_agent.run(
    "Research Tesla and identify its top competitors"
)

print(response)"""


"""from dotenv import load_dotenv
load_dotenv()

from agents.planner import planner_agent

task = "Analyze Apple, research competitors, and create a business strategy"
plan = planner_agent(task)

print(plan)"""


"""from agents.planner import planner_agent
from agents.researcher import research_agent
from agents.analyst import analyst_agent
from agents.writer import writer_agent
from memory.memory_store import MemoryStore
from dotenv import load_dotenv

load_dotenv()

memory = MemoryStore()

task = "Analyze Apple, research competitors, and generate a business strategy"

# 1️⃣ Plan
plan = planner_agent(task)
memory.save("plan", plan)

# 2️⃣ Research (mock-safe – tool-based)
research = research_agent.run("Apple company and competitors")
memory.save("research", research)

# 3️⃣ Analyze
analysis = analyst_agent(research)
memory.save("analysis", analysis)

# 4️⃣ Write
final_report = writer_agent(analysis)

print("\n===== FINAL STRATEGY REPORT =====\n")
print(final_report)"""





"""from agents.planner import planner_agent
from agents.analyst import analyst_agent
from agents.writer import writer_agent
from memory.memory_store import MemoryStore

# NOTE: Research agent skipped due to OpenAI quota
def mock_research_agent(query: str) -> str:
    return f"Mock research data for: {query}"

memory = MemoryStore()

task = "Analyze Apple, research competitors, and generate a business strategy"

# 1️⃣ Plan
plan = planner_agent(task)
memory.save("plan", plan)

# 2️⃣ Research (mocked)
research = mock_research_agent("Apple company and competitors")
memory.save("research", research)

# 3️⃣ Analyze
analysis = analyst_agent(research)
memory.save("analysis", analysis)

# 4️⃣ Write
final_report = writer_agent(analysis)

print("\n===== FINAL STRATEGY REPORT =====\n")
print(final_report)"""




from graph import agentic_graph

initial_state = {
    "task": "Analyze Apple, research competitors, and generate a business strategy",
    "plan": "",
    "research": "",
    "analysis": "",
    "report": ""
}

final_state = agentic_graph.invoke(initial_state)

print("\n===== FINAL STRATEGY REPORT =====\n")
print(final_state["report"])

