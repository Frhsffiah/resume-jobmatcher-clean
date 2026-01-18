import streamlit as st
import pandas as pd
import pickle
import fitz
import spacy
import re

# ============================
# PAGE CONFIG
# ============================
st.set_page_config(
    page_title="AI Resume Job Matcher",
    layout="wide"
)

# ============================
# LOAD MODEL & DATA
# ============================
MODEL_PATH = "model/svm_best_model3.pkl"
TFIDF_PATH = "model/tfidf3.pkl"
JOBS_PATH = "model/jobs_processed_final3.csv"

@st.cache_resource
def load_resources():
    svm_model = pickle.load(open(MODEL_PATH, "rb"))
    tfidf = pickle.load(open(TFIDF_PATH, "rb"))
    jobs_df = pd.read_csv(JOBS_PATH)

    jobs_df["clean_text"] = jobs_df["clean_text"].fillna("")

    nlp = spacy.load("en_core_web_sm", disable=["parser", "ner", "textcat"])
    return svm_model, tfidf, jobs_df, nlp


svm_model, tfidf, jobs_df, nlp = load_resources()
stopwords = nlp.Defaults.stop_words

# ============================
# FUNCTIONS
# ============================

def extract_text_from_pdf(uploaded_file):
    doc = fitz.open(stream=uploaded_file.read(), filetype="pdf")
    return "".join(page.get_text() for page in doc)


def preprocess_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z0-9 ]", " ", text)

    doc = nlp(text)
    tokens = [
        token.lemma_
        for token in doc
        if token.text not in stopwords
        and not token.is_punct
        and not token.is_space
        and not token.like_num
    ]
    return " ".join(tokens)


def recommend_jobs(pdf_file, top_k=3):
    raw = extract_text_from_pdf(pdf_file)
    clean = preprocess_text(raw)

    resume_vec = tfidf.transform([clean])
    category = svm_model.predict(resume_vec)[0]

    subset = jobs_df[jobs_df["job_category"] == category].copy()
    subset_vectors = tfidf.transform(subset["clean_text"])

    similarity = (subset_vectors * resume_vec.T).toarray().ravel()
    subset["similarity"] = similarity

    return category, subset.sort_values("similarity", ascending=False).head(top_k)


# ============================
# UI
# ============================

st.markdown("## 📄 AI Resume Job Matcher")
st.caption("Upload your resume and get AI-based job recommendations")

uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

if uploaded_file:
    if st.button("🔍 Predict Job & Recommend"):
        with st.spinner("Analyzing resume..."):
            category, jobs = recommend_jobs(uploaded_file)

        st.markdown("### 🎯 Predicted Job Category")
        st.info(category)

        st.markdown("### 💼 Top Job Recommendations")

        for _, row in jobs.iterrows():
            st.markdown(
                f"""
                **{row['job_title']}**  
                🏢 {row['company']}  
        
                ---
                """
            )

st.markdown("---")
st.caption("🎓 Final Year Project – AI Resume Job Matching System")
