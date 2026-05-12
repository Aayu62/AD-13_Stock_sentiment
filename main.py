from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import pickle

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

try:
    model = pickle.load(open("model.pkl", "rb"))
    vectorizer = pickle.load(open("vectorizer.pkl", "rb"))
except FileNotFoundError as exc:
    raise RuntimeError("Missing model.pkl or vectorizer.pkl. Run train.py first.") from exc

class InputText(BaseModel):
    texts: list[str]


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def serve_home():
    return FileResponse("static/index.html")

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post("/predict")
def predict(data: InputText):
    texts = [text.strip() for text in data.texts if isinstance(text, str) and text.strip()]
    if not texts:
        raise HTTPException(status_code=400, detail="Please provide at least one non-empty text entry.")

    try:
        X = vectorizer.transform(texts)
        predictions = model.predict(X)
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Prediction failed.") from exc

    results = []
    pos = 0
    neg = 0
    for text, pred in zip(texts, predictions):
        sentiment = "Positive" if pred == 1 else "Negative"
        results.append({"text": text, "sentiment": sentiment})
        pos += 1 if pred == 1 else 0
        neg += 1 if pred != 1 else 0

    total = len(texts)
    summary = {
        "positive_percent": round((pos / total) * 100, 2),
        "negative_percent": round((neg / total) * 100, 2),
    }

    return {"results": results, "summary": summary}

import uvicorn

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=10000)