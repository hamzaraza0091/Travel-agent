import os
from dotenv import load_dotenv

load_dotenv()

def tavily_search(query: str, max_results: int = 5) -> dict:
    """Search the web using Tavily (mock for demo)"""
    # In production, use: from tavily import TavilyClient
    # client = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))
    # return client.search(query=query, max_results=max_results)
    
    # For demo, return mock results
    return {
        "success": True,
        "query": query,
        "results": [
            {"title": f"Result for {query}", "url": "https://example.com"}
        ]
    }