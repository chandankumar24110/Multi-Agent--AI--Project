
def data_agent(state):
    task = state["task"]

    # Simulated data preparation
    data = {
        "input": task,
        "numbers": [1, 2, 3, 4, 5]
    }

    return {"data": data}
