from app.services.pdf_loader import PDFLoader
from app.services.text_splitter import TextSplitter
from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore


class IngestionPipeline:

    def __init__(self):

        self.pdf_loader = PDFLoader()
        self.text_splitter = TextSplitter()
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore(self.embedding_service)

    def ingest_pdf(self, file_path: str):

        documents = self.pdf_loader.load(file_path)

        chunks = self.text_splitter.split(documents)

        ids = self.vector_store.add_documents(chunks)

        return ids