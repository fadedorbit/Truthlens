import json
from rank_bm25 import BM25Okapi
from sentence_transformers import SentenceTransformer
import numpy as np

with open("chunks.json", encoding="utf-8") as f:
    chunks = json.load(f)
texts = [c["text"] for c in chunks]

# Keyword search (BM25)
bm25 = BM25Okapi([t.lower().split() for t in texts])

# Meaning search (embeddings, Hindi + English)
model = SentenceTransformer("models/embed")
emb = model.encode(texts, normalize_embeddings=True)

def hybrid_search(query, k=5):
    # rank by BM25
    bm = bm25.get_scores(query.lower().split())
    bm_rank = np.argsort(-bm)
    # rank by embeddings
    q = model.encode([query], normalize_embeddings=True)[0]
    em_rank = np.argsort(-(emb @ q))
    # Reciprocal Rank Fusion
    score = {}
    for rank_list in (bm_rank, em_rank):
        for r, idx in enumerate(rank_list[:50]):
            score[idx] = score.get(idx, 0) + 1 / (60 + r)
    top = sorted(score, key=score.get, reverse=True)[:k]
    return [chunks[i] for i in top]

if __name__ == "__main__":
    query = "दशमोत्तर छात्रवृत्ति 2026-27"
    for c in hybrid_search(query):
        print("-", c["source"], ":", c["text"][:200], "\n")