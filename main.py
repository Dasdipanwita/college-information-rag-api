from fastapi import FastAPI, HTTPException

from schemas import QuestionRequest
from rag import generate_answer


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