from langchain_core.prompts import ChatPromptTemplate


class PromptTemplate:

    def __init__(self):

        self.prompt = ChatPromptTemplate.from_template(
            """
            You are a helpful AI assistant.
            Answer the question using only the provided context.

            If the answer is not available in the context,
            say that you don't know.

            Context:
            {context}

            Question:
            {question}

            Answer:
            """
        )

    def get_prompt(self):
        return self.prompt