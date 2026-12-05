from sentence_transformers import SentenceTransformer, CrossEncoder

SentenceTransformer("paraphrase-multilingual-MiniLM-L12-v2").save("models/embed")
CrossEncoder("cross-encoder/mmarco-mMiniLMv2-L12-H384-v1").save("models/rerank")
CrossEncoder("cross-encoder/nli-deberta-v3-xsmall").save("models/nli_en")
CrossEncoder("MoritzLaurer/multilingual-MiniLMv2-L6-mnli-xnli").save("models/nli_hi")
print("Saved")