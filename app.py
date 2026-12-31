
import streamlit as st
import joblib
import os

st.set_page_config(
    page_title="CyberShield AI",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ CyberShield AI")
st.subheader("Intelligent Phishing Email Detection")

st.write(
    "Paste an email below to check whether it is Safe or Phishing."
)

@st.cache_resource
def load_models():

    model = joblib.load("phishing_model (1).pkl")
    tfidf = joblib.load("tfidf_vectorizer (1).pkl")

    return model, tfidf


try:
    model, tfidf = load_models()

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

            safe_probability = probabilities[0] * 100
            phishing_probability = probabilities[1] * 100

            st.divider()

            if prediction == 1:

                st.error("🚨 RESULT: PHISHING EMAIL")

            else:

                st.success("✅ RESULT: SAFE EMAIL")

            st.write(
                f"**Safe Probability:** {safe_probability:.2f}%"
            )

            st.write(
                f"**Phishing Probability:** {phishing_probability:.2f}%"
            )

            if prediction == 1:

                st.warning(
                    "Avoid clicking suspicious links or sharing "
                    "personal and financial information."
                )

            else:

                st.info(
                    "No phishing detected by the model. "
                    "Still verify the sender and links carefully."
                )

        else:

            st.warning("Please paste an email first.")

except Exception as e:

    st.error(f"Model loading error: {e}")




