from langchain.tools import tool

@tool
def web_search(query: str) -> str:
    """
    Search information about a company or competitors.
    """
    return f"Search results for: {query}"

