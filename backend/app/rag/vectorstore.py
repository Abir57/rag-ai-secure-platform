import uuid
import chromadb
from app.rag.embeddings import embed, embed_batch
from app.rag.chunking import chunk_text

client = chromadb.PersistentClient(path="db")
collection = client.get_or_create_collection(
    "rag",
    metadata={"hnsw:space": "cosine"}
)


# =========================
# ADD DOCS
# =========================
def add_docs(texts: list[str]):
    chunks = []

    for t in texts:
        chunks.extend(chunk_text(t))

    vectors = embed_batch(chunks)

    collection.add(
        documents=chunks,
        embeddings=vectors,
        ids=[str(uuid.uuid4()) for _ in chunks]
    )


# =========================
# SEARCH
# =========================
def search(query: str, k: int = 3):

    q_emb = embed(query)

    res = collection.query(
        query_embeddings=[q_emb],
        n_results=k
    )

    return {
        "documents": res.get("documents", [[]])[0],
        "metadatas": res.get("metadatas", [[]])[0],
        "distances": res.get("distances", [[]])[0]
    }