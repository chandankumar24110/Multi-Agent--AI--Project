
from fastapi import FastAPI
from pydantic import BaseModel
from mcp_servers.web_mcp.tools import web_search

app = FastAPI(title="Web MCP Server")


class SearchRequest(BaseModel):
    query: str


@app.post("/search")
def search(req: SearchRequest):
    results = web_search(req.query)
    return {"results": results}
