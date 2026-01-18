import pickle
import fitz  # PyMuPDF

# Load saved TF-IDF and SVM model
svm_model = pickle.load(open(r"C:\Users\User\FYP_JobMatcher\model\svm_model.pkl", "rb"))
tfidf = pickle.load(open(r"C:\Users\User\FYP_JobMatcher\model\tfidf.pkl", "rb"))

def extract_text_from_pdf(pdf_path):
    doc = fitz.open(pdf_path)
    text = ""
    for page in doc:
        text += page.get_text()
    return text

def predict_job(pdf_path):
    text = extract_text_from_pdf(pdf_path)
    text_transformed = tfidf.transform([text])
    prediction = svm_model.predict(text_transformed)
    return prediction[0]
