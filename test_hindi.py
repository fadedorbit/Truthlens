from search import hybrid_search

claims = [
    "दशमोत्तर छात्रवृत्ति 2026-27 बंद हो गई है",
    "Postmatric scholarship 2026-27 last date",
    "UP Postmatric scholarship OTR mandatory",
    "WHO health statistics 2026",
]
for q in claims:
    print("\nQUERY:", q)
    for c in hybrid_search(q, k=2):
        print(" -", c["source"], ":", c["text"][:90])