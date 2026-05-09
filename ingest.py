import pypdf
import ollama
import chromadb


def load_pdf(path: str) -> str:
    reader = pypdf.PdfReader(path)
    return "\n".join(page.extract_text() or "" for page in reader.pages)


def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> list[str]:
    words = text.split()
    stride = chunk_size - overlap
    return [
        " ".join(words[i : i + chunk_size])
        for i in range(0, len(words), stride)
        if words[i : i + chunk_size]
    ]


def ingest(path: str):
    text = load_pdf(path)
    print(f"Extracted {len(text.split())} words.")

    chunks = chunk_text(text)
    print(f"Created {len(chunks)} chunks.")

    client = chromadb.PersistentClient(path="./chroma_db")

    if "pdf_chunks" in [col.name for col in client.list_collections()]:
        client.delete_collection("pdf_chunks")

    collection = client.create_collection("pdf_chunks")

    for i, chunk in enumerate(chunks):
        response = ollama.embed(model="nomic-embed-text", input=chunk)
        collection.add(
            ids=[str(i)],
            embeddings=[response.embeddings[0]],
            documents=[chunk],
        )

    print("Ingestion complete.")
