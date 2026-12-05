import numpy as np
from verdict import nli_en, LABELS_EN
from rerank2 import search_and_rerank

claim = "One Time Registration is mandatory from session 2025-26 for UP scholarship."
best, score = search_and_rerank(claim, k=1)[0]
print("SOURCE:", best["source"], "| score", round(float(score), 2))
print("CHUNK:", best["text"][:300])
logits = nli_en.predict([(best["text"], claim)])[0]
p = np.exp(logits) / np.exp(logits).sum()
for l, x in zip(LABELS_EN, p):
    print(l, round(float(x), 2))