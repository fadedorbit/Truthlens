from sentence_transformers import CrossEncoder
from search import hybrid_search

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L-6-v2")

def search_and_rerank(query, k=3):
    cands = hybrid_search(query, k=10)
    scores = reranker.predict([(query, c["text"]) for c in cands])
    ranked = sorted(zip(cands, scores), key=lambda x: -x[1])
    return ranked[:k]

if __name__ == "__main__":
    for c, s in search_and_rerank("Postmatric scholarship 2026-27 last date"):
        print(round(float(s), 2), "|", c["source"], ":", c["text"][:150], "\n")