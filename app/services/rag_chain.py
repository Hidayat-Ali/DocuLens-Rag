
from langchain_core.output_parsers import StrOutputParser


class RAGChain:

    def __init__(self, retriever, prompt_template, llm_service):

        self.retriever = retriever
        self.prompt_template = prompt_template
        self.llm_service = llm_service

        self.chain = (
            self.prompt_template.get_prompt()
            | self.llm_service.llm
            | StrOutputParser()
        )

    def invoke(self, question: str) -> str:

        documents = self.retriever.invoke(question)

        context = "\n\n".join(
            document.page_content for document in documents
        )

        response = self.chain.invoke({
            "context": context,
            "question": question
        })

        return response
