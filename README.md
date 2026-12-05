# 🔍 TruthLens

A retrieval-augmented claim verification system. TruthLens checks whether a claim (for example, "a government scholarship has been discontinued") is **Supported**, **Contradicted** or **Unverified** using official notices as evidence.

**Core rule:** TruthLens never labels a claim *False* just because it couldn't find evidence. If no relevant evidence exists, the verdict is **Unverified**.

> First-check assistant, not a final authority. Always verify on the official website.

## Features
- Upload a PDF or paste text, and claims are extracted automatically
- English and Hindi support (including OCR for scanned PDFs)
- Hybrid search: BM25 + multilingual embeddings, fused with Reciprocal Rank Fusion
- Reranking with a multilingual cross-encoder
- Verdict using Natural Language Inference (NLI), with confidence and relevance thresholds
- Source attribution: every verdict shows the file and the evidence text
- Runs fully offline and free (no paid API)

## Pipeline
1. **OCR / extraction:** PDFs are read with PyMuPDF, scanned or Hindi-font PDFs use Tesseract OCR
2. **Chunking:** text is split into overlapping sentence chunks
3. **Hybrid search:** BM25 keyword search + sentence embeddings
4. **Reranking:** cross-encoder keeps the most relevant chunk
5. **Verdict:** if the relevance score is low, the result is Unverified; otherwise NLI decides Supported, Contradicted or Unverified
6. **UI:** Streamlit app shows the verdict and source

## Knowledge base
Official public documents:
- UP Scholarship Portal notices (Postmatric/Prematric 2026-27, OTR guidelines, general instructions): https://scholarship.up.gov.in
- PIB press releases on the National Overseas Scholarship: https://pib.gov.in

## Setup
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
Install [Tesseract OCR](https://github.com/UB-Mannheim/tesseract/wiki) (with Hindi language data), then:
```bash
cd backend
python ocr.py        # extract text from PDFs in ../data
python chunk.py      # build chunks
python save_models.py  # optional: save models locally for offline use
streamlit run app.py
```

## Evaluation
28 test claims (English and Hindi; Supported, Contradicted, Unverified):

| Metric | Result |
|---|---|
| Overall accuracy | 21 / 28 (75%) |
| English claims | 18 / 21 |
| Hindi claims | 3 / 7 |
| Wrong Supported/Contradicted verdicts | 0 |

All errors were "Unverified" (the system chose uncertainty over a wrong verdict).

## Limitations
- Hindi claims have lower recall because of a small multilingual NLI model and OCR noise
- No date check yet: an older notice may not contradict a newer claim
- Knowledge base is small (a few notices), so many claims fall to Unverified

## Future work
- Date-aware verification
- More notices and a larger evaluation set
- Better Hindi NLI model
- Optional LLM-generated explanations

## Tech stack
Python, PyMuPDF, Tesseract, sentence-transformers, rank_bm25, Streamlit