import ollama

from retriever import retrieve_context


def generate_answer(question):

    context, similarity_score = retrieve_context(question)
    if context is None:
      return {
        "question": question,
        "answer": "I don't have enough information to answer that question.",
        "context": None,
        "similarity_score": round(similarity_score, 4)
    }

    prompt = f"""
You are a helpful college information assistant.

Answer the question using ONLY the context provided below.

If the answer is not available in the context, say:
"I don't have enough information to answer that question."

Context:
{context}

Question:
{question}

Give a short and clear answer.
"""

    response = ollama.chat(
        model="qwen3:1.7b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    answer = response["message"]["content"]

    return {
        "question": question,
        "answer": answer,
        "context": context,
        "similarity_score": round(similarity_score, 4)

    }


if __name__ == "__main__":

    question = input("Ask a question: ")

    result = generate_answer(question)

    print("\nAnswer:")
    print(result["answer"])

    print("\nRetrieved Context:")
    print(result["context"])

    print("\nSimilarity Score:")
    print(result["similarity_score"])