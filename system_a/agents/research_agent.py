import requests

MCP_WEB_URL = "http://localhost:8001/search"


def research_agent(state):
    query = state["user_query"]

    response = requests.post(
        MCP_WEB_URL,
        json={"query": query},
        timeout=10
    )

    results = response.json()["results"]

    return {"research_notes": results}
