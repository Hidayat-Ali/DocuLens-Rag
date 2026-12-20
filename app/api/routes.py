
from fastapi import APIRouter

from app.models.schemas import QuestionRequest, AnswerResponse
from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore
from app.services.prompt_template import PromptTemplate
from app.services.llm_service import LLMService
from app.services.rag_chain import RAGChain


router = APIRouter()

# Initialize RAG components
embedding_service = EmbeddingService()
vector_store = VectorStore(embedding_service)

retriever = vector_store.get_retriever(k=3)

prompt_template = PromptTemplate()
llm_service = LLMService()

rag_chain = RAGChain(
    retriever=retriever,
    prompt_template=prompt_template,
    llm_service=llm_service
)


@router.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):

    answer = rag_chain.invoke(request.question)

    return AnswerResponse(
        question=request.question,
        answer=answer
    )
