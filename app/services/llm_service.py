# from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_aws import ChatBedrockConverse
import dotenv
import getpass
import os
from dotenv import load_dotenv

load_dotenv()

import os

# api_key = os.getenv("GEMINI_API_KEY")

# if not api_key:
#     raise ValueError("GEMINI_API_KEY environment variable is not set")


class LLMService:

    def __init__(self, model: str = "amazon.nova-micro-v1:0"):

        self.llm = ChatBedrockConverse(
            model="amazon.nova-micro-v1:0",
            region_name="us-east-1",
            temperature=0
        )

    def generate_response(self, prompt: str) -> str:

        response = self.llm.invoke(prompt)

        return response.text
