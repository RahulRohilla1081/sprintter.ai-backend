import os
from dotenv import load_dotenv

from llm.openai_llm import OpenAILLM
# from llm.gemini_llm import GeminiLLM

load_dotenv()

class LLMWrapper:
    def __init__(self):
        provider = os.getenv("LLM_PROVIDER", "openai").lower()
        if provider == "openai":
            self.llm = OpenAILLM()
        # elif provider == "gemini":
            # self.llm = GeminiLLM()
        else:
            raise ValueError(f"Unsupported LLM provider: {provider}")

    def invoke(self, messages: list[dict], max_tokens: int = 500) -> str:
        return self.llm.invoke(messages, max_tokens)
