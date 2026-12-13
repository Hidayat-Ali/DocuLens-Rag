# DocuLens-Rag

An AI-powered application that allows users to upload a PDF
and ask questions about its contents using Retrieval-Augmented
Generation (RAG).

## Problem

Finding specific information in lengthy PDF documents can be
time-consuming. DocuLens aims to make document exploration
easier through natural-language questions and grounded answers.

## Initial Features

- Upload one PDF document.
- Extract text and page information.
- Split the extracted text into chunks.
- Generate embeddings locally.
- Store embeddings in ChromaDB.
- Retrieve relevant content for a question.
- Generate answers using Gemini.
- Return relevant source pages with answers.

## Technology Stack

- Python
- LangChain
- FastAPI
- Hugging Face Sentence Transformers
- ChromaDB
- Gemini

## Initial Scope

The first version will support one PDF at a time.
The backend will be developed before choosing a frontend.

## Future Improvements

- RAG evaluation with Ragas.
- Tracing and monitoring with LangSmith.
- Advanced retrieval techniques.
- Docker containerization.
- Deployment on AWS and Google Cloud.
- Additional LLM provider support.
