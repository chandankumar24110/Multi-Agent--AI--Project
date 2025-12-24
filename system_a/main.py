from system_a.graph.graph import build_graph

if __name__ == "__main__":
    app = build_graph()

    result = app.invoke({
        "user_query": "Explain multi-agent systems",
        "plan": [],
        "research_notes": [],
        "final_answer": "",
        "confidence": 0.0,
        "iteration": 0
    })

    print("\nFINAL OUTPUT:\n")
    print(result["final_answer"])
    print("\nCONFIDENCE:", result["confidence"])
