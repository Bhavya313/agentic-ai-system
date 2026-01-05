from langchain.agents import initialize_agent, AgentType
from langchain.chat_models import ChatOpenAI
from tools.web_search import web_search


llm = ChatOpenAI(
    temperature=0,
    model="gpt-4o-mini"
)

research_agent = initialize_agent(
    tools=[web_search],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True
)

