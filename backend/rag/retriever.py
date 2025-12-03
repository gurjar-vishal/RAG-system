from backend.embeddings.embed import get_embed


def get_relevant(query, db):
    q_emb = get_embed(query)
    return db.search(q_emb)


