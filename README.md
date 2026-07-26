# College Information RAG API

A basic Retrieval-Augmented Generation (RAG) application built using FastAPI, Sentence Transformers, Ollama, and Qwen3.

The system retrieves relevant information from a local knowledge base and uses an open-source LLM to generate an answer based on the retrieved context.

## Features

- Retrieval-Augmented Generation (RAG)
- Local text knowledge base
- Text chunking
- Sentence embeddings
- Cosine similarity search
- Similarity threshold for irrelevant questions
- Local LLM using Ollama and Qwen3
- FastAPI REST API
- Pydantic request validation
- Swagger UI

## Tech Stack

- Python
- FastAPI
- Sentence Transformers
- all-MiniLM-L6-v2
- NumPy
- Ollama
- Qwen3 1.7B
- Pydantic
- Uvicorn

## How It Works

User Question
    ↓
Question Embedding
    ↓
Cosine Similarity Search
    ↓
Relevant Context Retrieval
    ↓
Similarity Threshold Check
    ↓
Qwen3 + Retrieved Context
    ↓
Generated Answer
    ↓
FastAPI JSON Response

## Knowledge Base

The application currently uses `knowledge.txt` as its local knowledge source.

The document is divided into chunks, and each chunk is converted into an embedding.

## Retrieval

The embedding model used is:

`all-MiniLM-L6-v2`

The user's question is converted into an embedding and compared with the knowledge-base chunk embeddings using cosine similarity.

The chunk with the highest similarity is selected.

A similarity threshold of `0.4` is used in this demo. If the best similarity score is below this threshold, the system does not send the retrieved text to the LLM.

## LLM

The project uses:

`qwen3:1.7b`

The model runs locally using Ollama.

The LLM is instructed to answer using the retrieved context.

## API Endpoint

### POST /ask

Example request:

```json
{
  "question": "How many books can students borrow?"
}
```

Example response:

```json
{
  "question": "How many books can students borrow?",
  "answer": "The students can borrow up to three books.",
  "context": "Students can borrow up to three books from the library at a time.",
  "similarity_score": 0.851
}
```

## Out-of-Context Handling

Example:

```json
{
  "question": "Who is the Prime Minister of India?"
}
```

If the similarity score is below the threshold:

```json
{
  "question": "Who is the Prime Minister of India?",
  "answer": "I don't have enough information to answer that question.",
  "context": null,
  "similarity_score": 0.0825
}
```

## Installation

Install Python dependencies:

```bash
pip install -r requirements.txt
```

Install Ollama separately and pull the model:

```bash
ollama pull qwen3:1.7b
```

## Run

Start the API:

```bash
python -m uvicorn main:app --reload
```

Open Swagger UI and test the `/ask` endpoint.

## Project Structure

```text
College Information RAG API/
├── main.py
├── schemas.py
├── rag.py
├── retriever.py
├── knowledge.txt
├── requirements.txt
├── README.md
└── .gitignore
```

## Limitations

- Uses a small local text knowledge base
- Retrieves only the best matching chunk
- Uses a manually selected similarity threshold
- Does not currently support PDF upload
- Does not use a vector database