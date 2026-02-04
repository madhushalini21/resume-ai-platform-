import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
import pickle

def train_vectorizer():
    df = pd.read_csv("resumes.csv")

    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(df["resume_text"])

    with open("vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)

    with open("model.pkl", "wb") as f:
        pickle.dump(X, f)

    print("Model and vectorizer saved successfully!")

if __name__ == "__main__":
    train_vectorizer()
