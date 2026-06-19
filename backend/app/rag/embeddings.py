from sentence_transformers import SentenceTransformer
from functools import lru_cache

# LOAD ONCE ONLY (important production)
model = SentenceTransformer("all-MiniLM-L6-v2")


@lru_cache(maxsize=2000)
def embed(text: str):
    return model.encode(text).tolist()


def embed_batch(texts: list[str]):
    return model.encode(texts, batch_size=32, show_progress_bar=False).tolist()