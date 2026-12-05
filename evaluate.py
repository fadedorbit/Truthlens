import json
from verdict import check_claim
data = json.load(open("eval_claims.json", encoding="utf-8"))
correct = 0
for d in data:
    v, why, src, s = check_claim(d["claim"])
    ok = v == d["expected"]
    correct += ok
    print("OK " if ok else "BAD", "|", d["expected"], "->", v, "|", d["claim"][:60])
print(f"\nAccuracy: {correct}/{len(data)}")