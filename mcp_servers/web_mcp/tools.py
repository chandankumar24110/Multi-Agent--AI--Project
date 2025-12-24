
def web_search(query: str) -> list[str]:
    """
    Simulated web search.
    Later this can call SerpAPI, Bing, etc.
    """
    return [
        f"Definition of {query}",
        f"Key components of {query}",
        f"Real-world use cases of {query}"
    ]
