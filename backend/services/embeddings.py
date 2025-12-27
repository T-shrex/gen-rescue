import faiss
import numpy as np
from openai import OpenAI
from config import EMBED_MODEL, OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

# NOTE: adjust EMBED_DIM if using a different embedding model
EMBED_DIM = 3072
index = faiss.IndexFlatL2(EMBED_DIM)
documents = []


def embed_text(text: str) -> np.ndarray:
    resp = client.embeddings.create(model=EMBED_MODEL, input=text)
    return np.array(resp.data[0].embedding, dtype="float32")


def add_document(text: str):
    vector = embed_text(text)
    index.add(vector.reshape(1, -1))
    documents.append(text)


def retrieve_docs(query: str, k: int = 3):
    if index.ntotal == 0:
        return []
    qvec = embed_text(query)
    k = min(k, index.ntotal)
    _, indices = index.search(qvec.reshape(1, -1), k)
    return [documents[i] for i in indices[0]]


def retrieve(query: str, k: int = 3):
    """Backwards-compatible wrapper used by other modules: `retrieve(query)`"""
    return retrieve_docs(query, k=k)
