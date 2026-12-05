import json, re

with open("extracted.json", encoding="utf-8") as f:
    docs = json.load(f)

chunks = []
for d in docs:
    # sentences todo (English "." aur Hindi "।" dono par)
    sents = re.split(r"(?<=[.!?।])\s+|\n{2,}", d["text"])
    sents = [s.strip().replace("\n", " ") for s in sents if len(s.strip()) > 20]
    # 3-3 sentences ka chunk, 1 overlap ke saath
    for i in range(0, len(sents), 2):
        piece = " ".join(sents[i:i+3])
        chunks.append({"id": len(chunks), "source": d["file"], "text": piece})

with open("chunks.json", "w", encoding="utf-8") as f:
    json.dump(chunks, f, ensure_ascii=False, indent=2)

print("Total chunks:", len(chunks))
for c in chunks[:3]:
    print("-", c["source"], ":", c["text"][:150])