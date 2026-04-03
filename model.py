import pandas as pd
import re
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import MultinomialNB
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


# ---------------------------
# 1. Load dataset
# ---------------------------
data = pd.read_csv("spam.csv", encoding='latin-1')

# Keep only useful columns
data = data[['v1', 'v2']]
data.columns = ['label', 'text']


# ---------------------------
# 2. Label encoding (IMPORTANT)
# ---------------------------
data['label'] = data['label'].map({'ham': 0, 'spam': 1})


# ---------------------------
# 3. Clean text
# ---------------------------
def clean_text(text):
    text = text.lower()
    text = re.sub(r'http\S+', '', text)       # remove URLs
    text = re.sub(r'\d+', '', text)           # remove numbers
    text = re.sub(r'[^\w\s]', '', text)       # remove punctuation
    text = re.sub(r'\s+', ' ', text).strip()  # remove extra spaces
    return text

data['text'] = data['text'].apply(clean_text)


# ---------------------------
# 4. Features & labels
# ---------------------------
X = data['text']
y = data['label']


# ---------------------------
# 5. Vectorization
# ---------------------------
vectorizer = TfidfVectorizer(stop_words='english', max_features=3000)
X_vectorized = vectorizer.fit_transform(X)


# ---------------------------
# 6. Train-test split
# ---------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X_vectorized, y, test_size=0.2, random_state=42
)


# ---------------------------
# 7. Train model
# ---------------------------
model = MultinomialNB()
model.fit(X_train, y_train)


# ---------------------------
# 8. Predictions
# ---------------------------
y_pred = model.predict(X_test)


# ---------------------------
# 9. Evaluation
# ---------------------------
accuracy = accuracy_score(y_test, y_pred)

print(f"\n✅ Accuracy: {accuracy * 100:.2f}%\n")

print("📊 Classification Report:")
print(classification_report(y_test, y_pred))

print("\n📉 Confusion Matrix (rows=true, cols=pred):")
print(confusion_matrix(y_test, y_pred))


# ---------------------------
# 10. Save everything
# ---------------------------
joblib.dump(model, "model.pkl")
joblib.dump(vectorizer, "vectorizer.pkl")
joblib.dump(accuracy, "accuracy.pkl")

print("\n💾 Model, vectorizer, and accuracy saved successfully!")