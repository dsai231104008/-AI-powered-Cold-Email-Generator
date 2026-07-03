import streamlit as st
from utils.llm_utils import get_llm
from utils.prompt import email_prompt
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import SentenceTransformerEmbeddings

# ---------- Page Config ----------
st.set_page_config(
    page_title="SmartMail AI",
    page_icon="📧",
    layout="centered"
)

# ---------- SaaS Styling ----------
st.markdown("""
<style>
body {
    background-color: #f4f6fa;
}
.main {
    background-color: white;
    padding: 2.5rem;
    border-radius: 18px;
}
h1 {
    color: #4A6CF7;
    text-align: center;
}
textarea {
    border-radius: 10px !important;
}
button[kind="primary"] {
    background-color: #4A6CF7;
}
</style>
""", unsafe_allow_html=True)

# ---------- Header ----------
st.markdown("<h1>📧 SmartMail AI</h1>", unsafe_allow_html=True)
st.markdown(
    "<p style='text-align:center;color:#6b7280;'>AI-powered cold email generator for job applications</p>",
    unsafe_allow_html=True
)

# ---------- Input ----------
job_desc = st.text_area(
    "📌 Paste Job Description",
    height=220,
    placeholder="Paste job description here..."
)

# ---------- Tone Selector ----------
tone = st.radio(
    "✍️ Select Email Tone",
    ["Formal", "Friendly"],
    horizontal=True
)

# ---------- Generate Button ----------
if st.button("✨ Generate Professional Email"):
    if not job_desc.strip():
        st.warning("Please enter a job description.")
    else:
        with st.spinner("Crafting your email..."):
            embeddings = SentenceTransformerEmbeddings(
                model_name="all-MiniLM-L6-v2"
            )

            db = Chroma(
                persist_directory="chroma_db",
                embedding_function=embeddings
            )

            docs = db.similarity_search(job_desc, k=2)
            portfolio = "\n".join([d.page_content for d in docs])

            llm = get_llm()
            prompt = email_prompt.format(
                job=job_desc,
                portfolio=portfolio,
                tone=tone
            )

            response = llm.invoke(prompt)

        st.success("✅ Email Generated Successfully!")

        st.text_area(
            "📨 Your Cold Email",
            response.content,
            height=260
        )

        st.download_button(
            label="⬇️ Download Email",
            data=response.content,
            file_name="cold_email.txt",
            mime="text/plain"
        )