import numpy as np
from sentence_transformers import SentenceTransformer


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Create smaller overlapping chunks
def create_chunks(text, chunk_size=800, overlap=150):
    chunks = []

    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        start = end - overlap

    return chunks


# Load default knowledge base
with open("knowledge.txt", "r", encoding="utf-8") as file:
    text = file.read()


chunks = create_chunks(text)

chunk_embeddings = model.encode(chunks)


# Update knowledge when a PDF is uploaded
def update_knowledge(text):
    global chunks, chunk_embeddings

    chunks = create_chunks(text)

    chunk_embeddings = model.encode(chunks)

    print(f"Created {len(chunks)} chunks")


# Retrieve top 2 relevant chunks
def retrieve_context(question):
    question_embedding = model.encode(question)

    similarities = []

    for chunk_embedding in chunk_embeddings:
        similarity = np.dot(
            question_embedding,
            chunk_embedding
        ) / (
            np.linalg.norm(question_embedding)
            * np.linalg.norm(chunk_embedding)
        )

        similarities.append(similarity)

    # Find top 2 chunks
    top_indices = np.argsort(similarities)[-2:][::-1]

    best_score = float(similarities[top_indices[0]])

    # Relevance threshold
    if best_score < 0.4:
        return None, best_score

    retrieved_chunks = [
        chunks[index]
        for index in top_indices
    ]

    context = "\n\n".join(retrieved_chunks)

    return context, best_score