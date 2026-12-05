import fitz
import os, json

DATA_DIR = "../data"

results = []
for name in os.listdir(DATA_DIR):
    if not name.lower().endswith(".pdf"):
        continue
    doc = fitz.open(os.path.join(DATA_DIR, name))
    text = "".join(page.get_text() for page in doc)
    results.append({"file": name, "pages": len(doc), "text": text})
    print(f"{name}: {len(doc)} pages, {len(text.strip())} characters")

with open("extracted.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)