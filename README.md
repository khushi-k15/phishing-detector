# 🚨 Cybersecurity & Social Engineering: AI-Based Phishing Detection System

## 📌 Problem Statement

The democratization of Generative AI tools has significantly lowered the technical barrier for cybercriminals to launch sophisticated, automated phishing campaigns and high-fidelity deepfake attacks, outstripping the defensive capabilities of traditional cybersecurity protocols.

---

## 🎯 Objective

To develop a machine learning-based system that detects phishing messages and classifies them as **safe or malicious**, serving as a foundational defense mechanism against cyber threats.

---

## ⚙️ Approach

This project focuses on **text-based phishing detection** using machine learning techniques. While the broader problem includes AI-generated threats and deepfakes, this implementation addresses phishing detection as a critical first step.

---

## 🛠️ Tech Stack

* Python
* Scikit-learn
* TF-IDF Vectorization
* Naive Bayes Classifier
* Streamlit

---

## 📊 Model Performance

* Accuracy: **97.31%**
* Phishing Recall: **80%**
* Dataset: SMS Spam Collection Dataset

---

## 🚀 Features

* Phishing vs Safe message classification
* Confidence score for predictions
* Risk level categorization (Low / Medium / High)
* Keyword-based explanation system
* Interactive web interface using Streamlit

---

## ▶️ How to Run

```bash
pip install -r requirements.txt
python model.py
streamlit run app.py
```

---

## 📁 Project Structure

```
app.py
model.py
spam.csv
requirements.txt
README.md
```

---

## 🔮 Future Scope

* Detection of AI-generated phishing using Large Language Models (LLMs)
* Integration of deepfake detection systems
* Real-time cybersecurity monitoring
* Advanced models (e.g., BERT, Transformers)

---

## 💡 Conclusion

This project provides a practical machine learning-based solution for phishing detection, contributing to cybersecurity efforts in mitigating modern AI-driven threats. It serves as a scalable foundation for handling more advanced attack vectors such as generative AI-based phishing and deepfakes.
