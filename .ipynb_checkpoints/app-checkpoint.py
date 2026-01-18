import streamlit as st
from predict_resume import predict_job

st.set_page_config(page_title="Internship Job Recommender", page_icon="💼")

# --- WELCOME SECTION ---
st.title("Hai, Welcome to My Internship Job Recommendation System!")
st.write("Upload your resume (PDF) and the system will recommend the most suitable IT internship role for you.")

# --- FILE UPLOADER ---
uploaded_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# --- PROCESS UPLOADED FILE ---
if uploaded_file is not None:
    # Save the uploaded resume temporarily
    temp_path = "uploaded_resume.pdf"
    with open(temp_path, "wb") as f:
        f.write(uploaded_file.read())

    # Predict job using SVM model
    predicted_job = predict_job(temp_path)

    # Display result
    st.success(f"✅ Based on your resume, the most suitable internship job role is:\n\n**🎯 {predicted_job}**")
