
import requests

SYSTEM_B_URL = "http://localhost:8002/execute"


def delegate_to_system_b(task: str) -> dict:
    response = requests.post(
        SYSTEM_B_URL,
        json={"task": task},
        timeout=15
    )
    response.raise_for_status()
    return response.json()
