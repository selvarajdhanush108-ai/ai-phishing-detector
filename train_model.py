import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

data = pd.read_csv("dataset/phishing_site_urls.csv")

X = data["URL"]
y = data["Label"]

vectorizer = TfidfVectorizer()

X_vec = vectorizer.fit_transform(X)

model = LogisticRegression()

model.fit(X_vec, y)

joblib.dump(model,"model/phishing_model.pkl")
joblib.dump(vectorizer,"model/vectorizer.pkl")

print("Model trained")