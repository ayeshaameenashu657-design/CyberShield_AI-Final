
import streamlit as st
import joblib
import os
import glob

st.set_page_config(
    page_title="CyberShield AI",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ CyberShield AI")
st.subheader("Intelligent Phishing Email Detection")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Show files available to Streamlit
files = os.listdir(BASE_DIR)

st.write("Files found by Streamlit:")
st.write(files)

# Find model files automatically
model_files = glob.glob(
    os.path.join(BASE_DIR, "phishing_model*.pkl")
)

vectorizer_files = glob.glob(
    os.path.join(BASE_DIR, "tfidf_vectorizer*.pkl")
)

if not model_files:
    st.error("Phishing model file not found!")

elif not vectorizer_files:
    st.error("TF-IDF vectorizer file not found!")

else:
    try:
        model = joblib.load(model_files[0])
        tfidf = joblib.load(vectorizer_files[0])

        st.success("AI Model Loaded Successfully!")

        email_text = st.text_area(
            "Enter Email Text",
            height=220,
            placeholder="Paste your email here..."
        )

        if st.button("🔍 Scan Email", use_container_width=True):

            if email_text.strip():

                email_vector = tfidf.transform([email_text])

                prediction = model.predict(email_vector)[0]
                probabilities = model.predict_proba(email_vector)[0]

                safe = probabilities[0] * 100
                phishing = probabilities[1] * 100

                st.divider()

                if prediction == 1:
                    st.error("🚨 RESULT: PHISHING EMAIL")
                else:
                    st.success("✅ RESULT: SAFE EMAIL")

                st.write(f"Safe Probability: {safe:.2f}%")
                st.write(f"Phishing Probability: {phishing:.2f}%")

            else:
                st.warning("Please enter an email.")

    except Exception as e:
        st.error(f"Model loading error: {e}")
