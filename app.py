import streamlit as st
import fitz
from claims import extract_claims
from verdict import check_claim

st.set_page_config(page_title="TruthLens", page_icon="🔍")
st.title("🔍 TruthLens")
st.caption("First-check assistant. Always verify on the official website.")

text = st.text_area("Paste text or a message to check", height=150)
file = st.file_uploader("...or upload a PDF", type=["pdf"])

if file is not None:
    doc = fitz.open(stream=file.read(), filetype="pdf")
    text = "".join(page.get_text() for page in doc)

if st.button("Check claims") and text.strip():
    claims = extract_claims(text)
    if not claims:
        st.info("No checkable claims found.")
    for c in claims:
        verdict, why, src, score = check_claim(c)
        icon = {"Supported": "✅", "Contradicted": "❌", "Unverified": "⚠️"}[verdict]
        st.markdown(f"### {icon} {verdict}")
        st.write(f"**Claim:** {c}")
        st.write(f"**Reason:** {why}")
        if why == "No relevant evidence found":
            st.caption("No relevant source found in the knowledge base.")
        else:
            with st.expander(f"Source: {src['source']}"):
                st.write(src["text"])
                st.caption(f"Relevance score: {score:.2f}")
        st.divider()