import streamlit as st
import joblib

# ---------------------------
# Load model files
# ---------------------------
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")
accuracy = joblib.load("accuracy.pkl")

# ---------------------------
# Page config
# ---------------------------
st.set_page_config(page_title="Phishing Detector", layout="centered")

st.title("🚨 AI Phishing Detector")
st.markdown("Detect whether a message is **Phishing (Spam)** or **Safe (Ham)**")

# Show model accuracy
st.info(f"📊 Model Accuracy: {accuracy*100:.2f}%")

# ---------------------------
# User input
# ---------------------------
user_input = st.text_area("✉️ Enter message/email:")

# ---------------------------
# Prediction
# ---------------------------
if st.button("Analyze"):

    if user_input.strip() == "":
        st.warning("⚠️ Please enter a message")
    else:
        vec = vectorizer.transform([user_input])

        prediction = model.predict(vec)[0]
        proba = model.predict_proba(vec)[0]
        confidence = max(proba) * 100

        st.divider()

        # ---------------------------
        # Output
        # ---------------------------
        if prediction == "spam":
            st.error(f"⚠️ Phishing Detected")
            st.write(f"🔴 Confidence: **{confidence:.2f}%**")
        else:
            st.success(f"✅ Safe Message")
            st.write(f"🟢 Confidence: **{confidence:.2f}%**")

        # ---------------------------
        # Extra info (optional but strong)
        # ---------------------------
        st.markdown("### 🔍 Model Insight")
        st.write(f"- Prediction Label: **{prediction.upper()}**")
        st.write(f"- Confidence Score: **{confidence:.2f}%**")