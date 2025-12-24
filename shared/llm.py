import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

load_dotenv()


class LLMClient:
    def __init__(self, use_mock: bool = False):
        self.use_mock = use_mock

        if not use_mock:
            api_key = os.getenv("OPENAI_API_KEY")
            if not api_key:
                raise ValueError("OPENAI_API_KEY not found in environment")

            self.llm = ChatOpenAI(
                model="gpt-4o-mini",
                temperature=0.2,
                api_key=api_key
            )
        else:
            self.llm = None

    def invoke(self, prompt: str) -> str:
        if self.use_mock:
            return f"[MOCK RESPONSE]\n{prompt}"

        response = self.llm.invoke(prompt)
        return response.content
