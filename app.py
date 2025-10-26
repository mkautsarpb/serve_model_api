from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import joblib


app = FastAPI(
    title="Naive Bayes Sentiment API",
    description="API untuk prediksi sentimen menggunakan model Naive Bayes + TF-IDF",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

model = joblib.load("naive_bayes_spam.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")

class TextInput(BaseModel):
    text: str

class PredictionOutput(BaseModel):
    prediction: str
    probability: float

@app.get("/")
def home():
    return {"message": "✅ Naive Bayes Sentiment API is running!"}

@app.post("/predict", response_model=PredictionOutput)
def predict(input_data: TextInput):
    text = input_data.text
    X = vectorizer.transform([text])
    pred_label = model.predict(X)[0]
    pred_proba = model.predict_proba(X).max()
    return {"prediction": str(pred_label), "probability": float(pred_proba)}
