from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from system_a.graph.graph import build_graph

app = FastAPI(title="Multi-Agent Research Assistant")

# Build LangGraph once at startup
graph = build_graph()


class QueryRequest(BaseModel):
    query: str


# ---------------- UI ----------------
@app.get("/", response_class=HTMLResponse)
def home():
    return """
<!DOCTYPE html>
<html>
<head>
    <title>Multi-Agent Research Assistant</title>
    <style>
        body {
            font-family: 'Segoe UI', Arial, sans-serif;
            background: #f4f6f8;
            margin: 0;
            padding: 0;
        }
        .container {
            max-width: 720px;
            margin: 60px auto;
            background: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        h1 { margin-top: 0; }
        input {
            width: 100%;
            padding: 12px;
            font-size: 16px;
            margin-top: 10px;
        }
        button {
            margin-top: 15px;
            padding: 12px 20px;
            font-size: 16px;
            background: #2563eb;
            color: white;
            border: none;
            border-radius: 6px;
            cursor: pointer;
        }
        .output {
            margin-top: 25px;
            padding: 15px;
            background: #f9fafb;
            border-radius: 6px;
            white-space: pre-wrap;
        }
        .confidence {
            margin-top: 10px;
            display: inline-block;
            padding: 6px 10px;
            background: #e0f2fe;
            color: #0369a1;
            border-radius: 6px;
            font-size: 14px;
        }
        .error {
            color: #b91c1c;
            background: #fee2e2;
            padding: 10px;
            border-radius: 6px;
        }
    </style>
</head>
<body>

<div class="container">
    <h1>🤖 Multi-Agent Research Assistant</h1>
    <p>Ask a question and agents will collaborate to answer.</p>

    <input id="query" placeholder="e.g. Explain multi-agent systems" />
    <button id="btn" onclick="send()">Submit</button>

    <div id="output" class="output" style="display:none;"></div>
</div>

<script>
async function send() {
    const query = document.getElementById("query").value;
    const output = document.getElementById("output");
    const btn = document.getElementById("btn");

    output.style.display = "block";
    output.innerText = "⏳ Processing...";
    btn.disabled = true;

    try {
        const res = await fetch("/query", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({query})
        });

        const data = await res.json();

        output.innerHTML =
            data.answer +
            "<br><span class='confidence'>Confidence: " +
            data.confidence +
            "</span>";

    } catch (err) {
        output.innerHTML =
            "<div class='error'>❌ Server error</div>";
    }

    btn.disabled = false;
}
</script>

</body>
</html>
"""


# ---------------- API ----------------
@app.post("/query")
def run_query(req: QueryRequest):
    try:
        result = graph.invoke({
            "user_query": req.query,
            "plan": [],
            "research_notes": [],
            "final_answer": "",
            "confidence": 0.0,
            "iteration": 0
        })

        return {
            "answer": result.get("final_answer", "No answer generated"),
            "confidence": result.get("confidence", 0.0)
        }

    except Exception as e:
        return {
            "answer": "⚠️ Unable to generate response (LLM quota or error).",
            "confidence": 0.0
        }
