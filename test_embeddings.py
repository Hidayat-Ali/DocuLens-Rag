from app.services.embedding_service import EmbeddingService
service = EmbeddingService()
texts = [
    "Artificial intelligence is transforming healthcare.",
    "Machine learning helps computers learn from data."
]
#Generate embeddings for the documents
document_embeddings = service.embed_documents(texts)
print("Document Embeddings:", document_embeddings)