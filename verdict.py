import re
import numpy as np
from sentence_transformers import CrossEncoder
from rerank2 import search_and_rerank

nli_en = CrossEncoder("models/nli_en")
LABELS_EN = ["contradiction", "entailment", "neutral"]
nli_hi = CrossEncoder("models/nli_hi")
LABELS_HI = ["entailment", "neutral", "contradiction"]

RELEVANCE_MIN = 1.0
CONFIDENCE_MIN = 0.70

def is_hindi(text):
    return bool(re.search(r"[\u0900-\u097F]", text))

def check_claim(claim):
    best, score = search_and_rerank(claim, k=1)[0]
    if score < RELEVANCE_MIN:
        return "Unverified", "No relevant evidence found", best, score
    model, labels = (nli_hi, LABELS_HI) if is_hindi(claim) else (nli_en, LABELS_EN)
    sents = [s.strip() for s in re.split(r"(?<=[.!?।])\s+", best["text"]) if len(s.strip()) > 15] or [best["text"]]
    pairs = [(s, claim) for s in sents]
    all_logits = model.predict(pairs)
    probs = np.exp(all_logits) / np.exp(all_logits).sum(axis=1, keepdims=True)
    labels_idx = {l: i for i, l in enumerate(labels)}
    strong = max(range(len(sents)), key=lambda i: max(probs[i][labels_idx["entailment"]], probs[i][labels_idx["contradiction"]]))
    logits = all_logits[strong]
    p = np.exp(logits) / np.exp(logits).sum()
    label, conf = labels[int(p.argmax())], float(p.max())
    if label == "entailment" and conf >= CONFIDENCE_MIN:
        return "Supported", f"confidence {conf:.2f}", best, score
    if label == "contradiction" and conf >= CONFIDENCE_MIN:
        return "Contradicted", f"confidence {conf:.2f}", best, score
    return "Unverified", "Evidence unclear", best, score

if __name__ == "__main__":
    claims = [
        "दशमोत्तर छात्रवृत्ति 2026-27 बंद हो गई है",
        "Postmatric scholarship 2026-27 has been discontinued.",
        "WHO health statistics 2026 report released",
        "National Overseas Scholarship is for Scheduled Tribe students.",
    ]
    for c in claims:
        v, why, src, s = check_claim(c)
        print(f"\nCLAIM: {c}\nVERDICT: {v} ({why}) | score {s:.2f} | {src['source']}")