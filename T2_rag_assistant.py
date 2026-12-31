# Minimal RAG retrieval-and-answer flow (pseudocode-style Python).
# Connect embed_text() and ask_llm() to your chosen provider/vector store.

documents = [
    {"source": "internship_guide.txt",
     "text": "Interns submit weekly progress reports to their mentor."},
    {"source": "project_policy.txt",
     "text": "Project submissions must include source code and a short report."}
]


def split_into_chunks(text, size=500):
    return [text[i:i + size] for i in range(0, len(text), size)]


chunks = []
for doc in documents:
    for part in split_into_chunks(doc["text"]):
        chunks.append({"text": part, "source": doc["source"]})


# Replace these two functions with real embedding, vector search,
# and LLM API calls.
def embed_text(text):
    raise NotImplementedError("Connect an embedding model here")


def retrieve(question, top_k=3):
    question_vector = embed_text(question)
    # Search your vector database using question_vector.
    # Return the top matching chunk records.
    raise NotImplementedError("Connect FAISS/Chroma/vector search here")


def answer_question(question, retrieved_chunks):
    context = "\n".join(
        f"Source: {c['source']}\nContent: {c['text']}"
        for c in retrieved_chunks
    )
    prompt = (
        "Answer using only the context below. "
        "If the answer is missing, say it was not found.\n"
        f"Context:\n{context}\nQuestion: {question}"
    )
    # Send prompt to your LLM API and return its answer.
    raise NotImplementedError("Connect your LLM API here")
