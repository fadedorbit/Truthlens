from sentence_transformers import CrossEncoder
from search import hybrid_search

reranker = CrossEncoder("models/rerank")
def search_and_rerank(query, k=3):
    cands = hybrid_search(query, k=10)
    scores = reranker.predict([(query, c["text"]) for c in cands])
    ranked = sorted(zip(cands, scores), key=lambda x: -x[1])
    return ranked[:k]

if __name__ == "__main__":
    for q in ["दशमोत्तर छात्रवृत्ति 2026-27 बंद हो गई है",
              "Postmatric scholarship 2026-27 last date",
              "WHO health statistics 2026"]:
        print("\nQUERY:", q)
        for c, s in search_and_rerank(q):
            print(f" {s:.2f} | {c['source']} : {c['text'][:70]}")
