import streamlit as st
import re

from summarizer import load_model, summarize_dialogue

st.set_page_config(page_title="AI Text Summarizer", page_icon="📝")


@st.cache_resource(show_spinner="Model load ho raha hai...")
def get_model():
    return load_model()


st.title("AI Text Summarizer")
st.caption("Powered by HuggingFace Transformer")

tokenizer, model, device = get_model()

with st.form("summarization-form"):
    text = st.text_area("Enter Your Text", height=220,
                        placeholder="Write or paste your content here...")
    submitted = st.form_submit_button("✨ Summarize Text")

if submitted:
    if not text.strip():
        st.warning("Please enter some text first.")
    else:
        with st.spinner("Generating summary..."):
            summary = summarize_dialogue(text, tokenizer, model, device)
        st.subheader("📝 Generated Summary")
        summary = re.sub(r"(^|[.!?]\s+)([a-z])",
                         lambda m: m.group(1) + m.group(2).upper(), summary)
        for name in re.findall(r"^\s*(\w+):", text, flags=re.M):
            summary = re.sub(rf"\b{re.escape(name)}\b", name, summary, flags=re.I)
        st.write(summary)
