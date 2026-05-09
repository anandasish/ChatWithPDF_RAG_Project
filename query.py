import ollama
import chromadb


def get_relevant_chunks(query: str, n_results: int = 3) -> list[str]:
    response = ollama.embed(model="nomic-embed-text", input=query)
    query_embedding = response.embeddings[0]

    client = chromadb.PersistentClient(path="./chroma_db")
    collection = client.get_collection("pdf_chunks")

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
    )

    documents = results["documents"]
    if not documents:
        return []
    return documents[0]


def answer_question(query: str) -> str:
    chunks = get_relevant_chunks(query)
    if not chunks:
        return "I don't know."

    context = "\n\n".join(chunks)
    prompt = (
        "Answer the question using only the context below. "
        "If the answer cannot be found in the context, reply with \"I don't know.\"\n\n"
        f"Context:\n{context}\n\n"
        f"Question: {query}"
    )

    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.message.content