from sentence_transformers import SentenceTransformer
import numpy as np


# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


# Read knowledge base
with open("knowledge.txt", "r", encoding="utf-8") as file:
    text = file.read()


# Split document into chunks
chunks = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]


# Convert chunks into embeddings
chunk_embeddings = model.encode(chunks)


def retrieve_context(question):
    question_embedding = model.encode(question)

    similarities = []

    for chunk_embedding in chunk_embeddings:
        similarity = np.dot(question_embedding, chunk_embedding) / (
            np.linalg.norm(question_embedding)
            * np.linalg.norm(chunk_embedding)
        )

        similarities.append(similarity)

    best_index = np.argmax(similarities)
    best_score = float(similarities[best_index])

    # Reject weak matches
    if best_score < 0.4:
        return None, best_score

    return chunks[best_index], best_score


# Test
if __name__ == "__main__":
    question = input("Ask a question: ")

    context, score = retrieve_context(question)

    print("\nRetrieved Context:")
    print(context)

    print("\nSimilarity Score:")
    print(score)