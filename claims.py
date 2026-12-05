import re

KEYWORDS = ["discontinue", "last date", "extended", "announced", "launched",
            "released", "increased", "reduced", "mandatory", "closed", "stopped",
            "बंद", "अंतिम तिथि", "बढ़ाई", "घोषित", "अनिवार्य", "शुरू"]

def extract_claims(text):
    sents = re.split(r"(?<=[.!?।])\s+|\n+", text)
    claims = []
    for s in sents:
        s = s.strip()
        has_number = bool(re.search(r"\d", s))
        has_keyword = any(k in s.lower() for k in KEYWORDS)
        if 15 < len(s) < 300 and (has_keyword or has_number):
            claims.append(s)
    return claims

if __name__ == "__main__":
    sample = """Big news! Postmatric scholarship 2026-27 has been discontinued.
    Everyone please share this. The last date for OTR registration is extended to 31 December.
    My cousin got a job last week. WHO released its 2026 health statistics report."""
    for c in extract_claims(sample):
        print("-", c)