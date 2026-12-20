from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="DocuLens RAG API",
    description="An AI-powered PDF question-answering application",
    version="1.0.0"
)
app.include_router(router)
@app.get("/")
def read_root():
    return {"message": "Welcome to the DocuLens RAG API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}