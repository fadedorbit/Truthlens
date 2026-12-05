import json
for d in json.load(open("extracted.json", encoding="utf-8")):
    print("\n=====", d["file"], "=====")
    print(d["text"][:400].replace("\n", " "))