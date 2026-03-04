from flask import Flask, request, jsonify
from flask_cors import CORS

import joblib
import csv

from utils.feature_extractor import extract_features

app = Flask(__name__)
CORS(app)

model = joblib.load("model/phishing_model.pkl")
vectorizer = joblib.load("model/vectorizer.pkl")

REPORT_FILE = "dataset/reported_urls.csv"


def report_count(url):

    count = 0

    try:
        with open(REPORT_FILE) as f:

            reader = csv.reader(f)

            for row in reader:
                if row[0] == url:
                    count += 1
    except:
        pass

    return count


@app.route("/predict", methods=["POST"])
def predict():

    url = request.json["url"]

    reports = report_count(url)

    if reports >= 5:
        return jsonify({
            "prediction":"bad",
            "risk":95,
            "source":"community reports"
        })

    vec = vectorizer.transform([url])

    pred = model.predict(vec)[0]

    prob = model.predict_proba(vec)[0]

    risk = round(max(prob) * 100)

    features = extract_features(url)

    return jsonify({

        "url":url,
        "prediction":pred,
        "risk":risk,
        "features":features

    })


@app.route("/report", methods=["POST"])
def report():

    url = request.json["url"]

    with open(REPORT_FILE,"a") as f:

        writer = csv.writer(f)

        writer.writerow([url,"bad"])

    return jsonify({"message":"reported"})

import os

if __name__ == "__main__":
    
    port = int(os.environ.get("PORT", 5000))
    
    app.run(host="0.0.0.0", port=port)
