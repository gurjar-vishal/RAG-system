from backend.ingestion.pdf_reader import read_pdf
from backend.ingestion.clean_text import clean

from backend.rag.chunker import make_chunks
from backend.embeddings.embed import get_embed
from backend.embeddings.vector_store import VectorDB
from backend.rag.retriever import get_relevant
from backend.rag.generator import get_answer

db = VectorDB()

def process_file(path):
    text = read_pdf(path)
    text = clean(text)
    parts = make_chunks(text)

    for p in parts:
        emb = get_embed(p)
        db.add(emb, p)

def ask(query):
    context_parts = get_relevant(query, db)
    context = "\n".join(context_parts)
    return get_answer(context, query)
