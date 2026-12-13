
from langchain_core.documents import Document

from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore


# 1. Initialize embedding and vector store services
embedding_service = EmbeddingService()
vector_store = VectorStore(embedding_service)


# 2. Create sample documents
documents = [
    Document(
        page_content="Machine learning enables computers to learn from data.",
        metadata={"page": 1, "source": "sample.pdf"},
    ),
    Document(
        page_content="Deep learning uses neural networks with multiple layers.",
        metadata={"page": 2, "source": "sample.pdf"},
    ),
    Document(
        page_content="Python is a popular programming language for AI.",
        metadata={"page": 3, "source": "sample.pdf"},
    ),
]


# 3. Add documents to ChromaDB
ids = vector_store.add_documents(documents)

print("\nStored document IDs:", ids)


# 4. Search for relevant documents
results = vector_store.similarity_search(
    query="What is deep learning?",
    k=2,
)


# 5. Display search results
print("\nSearch Results:")

for result in results:
    print("\nContent:", result.page_content)
    print("Metadata:", result.metadata)
