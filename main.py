from fastapi import FastAPI
from pydantic import BaseModel
import pickle
from fastapi.staticfiles import StaticFiles

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")


model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

class InputText(BaseModel):
    texts: list[str]

from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
from fastapi.responses import FileResponse

@app.get("/")
def serve_home():
    return FileResponse("static/index.html")

@app.post("/predict")
def predict(data: InputText):
    texts = data.texts
    X = vectorizer.transform(texts)
    predictions = model.predict(X)

    results = []
    pos = 0
    neg = 0

    for text, pred in zip(texts, predictions):
        if pred == 1:
            sentiment = "Positive"
            pos += 1
        else:
            sentiment = "Negative"
            neg += 1
        
        results.append({
            "text": text,
            "sentiment": sentiment
        })

    total = len(texts)

    summary = {
        "positive_percent": round((pos/total)*100, 2),
        "negative_percent": round((neg/total)*100, 2)
    }

    return {
        "results": results,
        "summary": summary
    }

import uvicorn

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=10000)