# College Information RAG API

A Retrieval-Augmented Generation (RAG) API built using FastAPI that answers questions from uploaded PDF documents.

The system supports both text-based PDFs and scanned PDFs using OCR.

## Features

- Upload PDF documents through FastAPI
- Extract text from normal PDFs
- OCR fallback for scanned PDFs using Tesseract
- Split extracted text into overlapping chunks
- Generate embeddings using Sentence Transformers
- Retrieve relevant chunks using cosine similarity
- Use top-k context retrieval
- Generate answers using Qwen3 through Ollama
- Reject questions when relevant information is not available
- Interactive API testing through Swagger UI

## Tech Stack

- Python
- FastAPI
- Sentence Transformers
- PyPDF
- PyMuPDF
- Tesseract OCR
- Pytesseract
- Ollama
- Qwen3
- Uvicorn

## Architecture

User uploads PDF
→ Text Extraction
→ OCR fallback if required
→ Text Chunking
→ Embedding Generation
→ User Question
→ Question Embedding
→ Cosine Similarity
→ Relevant Context Retrieval
→ Qwen3
→ Generated Answer
→ JSON Response

## Example

Question:

What is Microsoft Word?

Answer:

Microsoft Word is a word processing software used to create and edit text documents.

The API also returns the retrieved context and similarity score.

## Run Locally

Create and activate a virtual environment.

Install dependencies:

pip install -r requirements.txt

Start Ollama and make sure the required Qwen3 model is available.

Start the API:

python -m uvicorn main:app --reload

Open Swagger UI in your browser at the local `/docs` endpoint.

## API Endpoints

### GET /
Checks whether the API is running.

### POST /upload
Uploads and processes a PDF document.

### POST /ask
Accepts a question and returns an answer generated from retrieved document context.

## OCR Support

For normal PDFs, text is extracted directly.

If sufficient text cannot be extracted, the application treats the PDF as scanned and uses Tesseract OCR to extract text from page images.

## Future Improvements

- Vector database integration
- Support for multiple uploaded documents
- Source/page citations
- Improved OCR preprocessing
- Web-based frontend