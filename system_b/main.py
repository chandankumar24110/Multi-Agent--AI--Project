
from system_b.graph.graph import build_graph


if __name__ == "__main__":
    app = build_graph()

    result = app.invoke({
        "task": "Calculate sum of numbers",
        "data": None,
        "result": None,
        "evaluation": "",
        "report": ""
    })

    print("\nSYSTEM B OUTPUT:\n")
    print(result["report"])
