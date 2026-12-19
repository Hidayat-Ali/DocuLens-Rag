from langchain_google_genai import ChatGoogleGenerativeAI
import dotenv
import getpass
import os
from dotenv import load_dotenv

load_dotenv()

if "GEMINI_API_KEY" not in os.environ:
    os.environ["GEMINI_API_KEY"] = getpass.getpass("Enter your Gemini API key: ")


class LLMService:

    def __init__(self, model: str = "gemini-2.5-flash"):

        self.llm = ChatGoogleGenerativeAI(
            model=model,
            temperature=0
        )

    def generate_response(self, prompt: str) -> str:

        response = self.llm.invoke(prompt)

        return response.text
