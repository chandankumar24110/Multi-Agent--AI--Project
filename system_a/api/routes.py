from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from system_a.graph.graph import build_graph

app = FastAPI(title="System A - Multi-Agent Research Engine")
graph = build_graph()


class QueryRequest(BaseModel):
    query: str


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Multi-Agent Research Assistant</title>
    </head>
    <body style="font-family: Arial; margin: 40px;">
        <h2>Multi-Agent Research Assistant</h2>
        <p>Ask a question and the agents will collaborate to answer.</p>

        <input id="query" type="text" style="width: 400px;" placeholder="Ask a question..." />
        <button onclick="send()">Submit</button>

        <h3>Response:</h3>
        <pre id="output" style="background:#f4f4f4;padding:10px;"></pre>

        <script>
            async function send() {
                const q = document.getElementById("query").value;

                const res = await fetch("/query", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({ query: q })
                });

                const data = await res.json();
                document.getElementById("output").innerText =
                    data.answer + "\\n\\nConfidence: " + data.confidence;
            }
        </script>
    </body>
    </html>
    """


@app.post("/query")
def run_query(req: QueryRequest):
    result = graph.invoke({
        "user_query": req.query,
        "plan": [],
        "research_notes": [],
        "final_answer": "",
        "confidence": 0.0,
        "iteration": 0
    })

    return {
        "answer": result["final_answer"],
        "confidence": result["confidence"]
    }
