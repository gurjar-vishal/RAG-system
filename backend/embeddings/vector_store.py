import faiss
import numpy as np

class VectorDB:
    def __init__(self):
        self.chunks = []
        self.index = faiss.IndexFlatL2(384)

    def add(self, emb, chunk):
        arr = np.array([emb]).astype("float32")
        self.index.add(arr)
        self.chunks.append(chunk)

    def search(self, q_emb, k=3):
        arr = np.array([q_emb]).astype("float32")
        distances, ids = self.index.search(arr, k)
        result = []
        for i in ids[0]:
            result.append(self.chunks[i])
        return result
