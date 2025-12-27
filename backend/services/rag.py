from services.embeddings import retrieve
from services.llm import generate_answer
from utils.safety import validate_output


def retrieve_context(query: str):
    docs = retrieve(query)
    return "\n".join(docs)


def rag_response(query: str):
    """Backward-compatible helper: full RAG answer for direct endpoints."""
    context = retrieve_context(query)
    raw_answer = generate_answer(context, query)
    return validate_output(raw_answer)
