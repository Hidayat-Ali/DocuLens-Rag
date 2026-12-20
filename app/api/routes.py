
from fastapi import APIRouter, UploadFile, File, HTTPException
import tempfile
import os

from app.services.ingestion_pipeline import IngestionPipeline
from app.models.schemas import QuestionRequest, AnswerResponse
from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore
from app.services.prompt_template import PromptTemplate
from app.services.llm_service import LLMService
from app.services.rag_chain import RAGChain


router = APIRouter()
ingestion_pipeline = IngestionPipeline()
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
@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported."
        )

    try:
        with tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".pdf"
        ) as temp_file:

            temp_file.write(await file.read())
            temp_path = temp_file.name

        try:
            ids = ingestion_pipeline.ingest_pdf(temp_path)
        finally:
            os.remove(temp_path)

        return {
            "message": "Document uploaded successfully.",
            "filename": file.filename,
            "chunks_added": len(ids)
        }

    except HTTPException:
        raise

    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail=f"Document processing failed: {str(exc)}"
        )
