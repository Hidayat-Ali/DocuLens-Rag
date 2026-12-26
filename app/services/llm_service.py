from langchain_google_genai import ChatGoogleGenerativeAI
import dotenv
import getpass
import os
from dotenv import load_dotenv

load_dotenv()

import os

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY environment variable is not set")


class LLMService:

    def __init__(self, model: str = "gemini-2.5-flash"):

        self.llm = ChatGoogleGenerativeAI(
            model=model,
            temperature=0
        )

    def generate_response(self, prompt: str) -> str:

        response = self.llm.invoke(prompt)

        return response.text
