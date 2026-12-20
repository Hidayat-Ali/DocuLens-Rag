from fastapi import FastAPI
from app.api.routes import router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    title="DocuLens RAG API",
    description="An AI-powered PDF question-answering application",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)
@app.get("/")
def read_root():
    return {"message": "Welcome to the DocuLens RAG API!"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}