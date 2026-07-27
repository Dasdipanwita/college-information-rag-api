from schemas import QuestionRequest
from rag import generate_answer
from fastapi import FastAPI, HTTPException, UploadFile, File

from pdf_processor import extract_text_from_pdf
from retriever import update_knowledge

app = FastAPI(
    title="College Information RAG API",
    description="A basic RAG API using Sentence Transformers, Ollama and Qwen3",
    version="1.0"
)


@app.get("/")
def home():
    return {
        "message": "College Information RAG API is running"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):
    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    result = generate_answer(question)

    return result
@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed"
        )

    text = extract_text_from_pdf(file.file)

    if not text:
        raise HTTPException(
            status_code=400,
            detail="No text could be extracted from the PDF"
        )

    update_knowledge(text)

    return {
        "message": "PDF processed successfully",
        "filename": file.filename
    }