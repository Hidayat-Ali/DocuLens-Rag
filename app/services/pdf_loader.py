from pathlib import Path

import pymupdf
from langchain_core.documents import Document


class PDFLoader:

    def load(self, file_path: str) -> list[Document]:

        pdf_path = Path(file_path)

        if not pdf_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if pdf_path.suffix.lower() != ".pdf":
            raise ValueError(
                f"Invalid file type: {pdf_path.suffix}. Only PDF files are supported."
            )

        documents = []

        with pymupdf.open(pdf_path) as pdf:
            for page_number, page in enumerate(pdf, start=1):

                text = page.get_text()

                document = Document(
                    page_content=text,
                    metadata={
                        "source": str(pdf_path),
                        "page": page_number
                    }
                )

                documents.append(document)

        return documents