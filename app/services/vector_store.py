from langchain_chroma import Chroma
from app.services.embedding_service import EmbeddingService
from langchain_core.documents import Document
from pathlib import Path
class VectorStore:
    def __init__(self, embedding_service: EmbeddingService):
        self.embedding_service = embedding_service
        self.collection_name = "my_collection"
        self.persist_directory = Path("rag_db")
        
        self.persist_directory.mkdir(parents=True, exist_ok=True)
        self.vector_store = Chroma(
            collection_name=self.collection_name,
            embedding_function= self.embedding_service.embeddings,
            persist_directory= str(self.persist_directory),  # Where to save data locally, remove if not necessary
        )

    def add_documents(self,documents: list[Document],ids: list[str] | None = None,) -> list[str]:

            return self.vector_store.add_documents(
                documents=documents,
                ids=ids,
            )
    def similarity_search(self,query: str,k: int = 4,metadata_filter: dict | None = None,) -> list[Document]:

            return self.vector_store.similarity_search(
                query=query,
                k=k,
                filter=metadata_filter,
            )
    
    def delete_documents(self, ids: list[str]) -> None:

        self.vector_store.delete(ids=ids)
        
    def similarity_search_with_score(
        self,query: str,k: int = 4,metadata_filter: dict | None = None,):
        return self.vector_store.similarity_search_with_score(
        query=query,
        k=k,
        filter=metadata_filter,
        )
    def get_retriever(self, k: int = 4):
        return self.vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": k}
        )