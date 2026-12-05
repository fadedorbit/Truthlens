import fitz, os, json, io
import pytesseract
from PIL import Image

pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

DATA_DIR = "../data"
results = []

for name in os.listdir(DATA_DIR):
    if not name.lower().endswith(".pdf"):
        continue
    doc = fitz.open(os.path.join(DATA_DIR, name))
    d_name=name
    text = "".join(page.get_text() for page in doc)
    method = "text"
    if len(text.strip()) < 100 or d_name in ("gov_notice_91.pdf", "gov_notice_92.pdf"):
        method = "ocr"
        text = ""
        for page in doc:
            pix = page.get_pixmap(dpi=200)
            img = Image.open(io.BytesIO(pix.tobytes("png")))
            text += pytesseract.image_to_string(img, lang="eng+hin") + "\n"
    results.append({"file": name, "pages": len(doc), "method": method, "text": text})
    print(f"{name}: {method}, {len(text.strip())} characters")

with open("extracted.json", "w", encoding="utf-8") as f:
    json.dump(results, f, ensure_ascii=False, indent=2)