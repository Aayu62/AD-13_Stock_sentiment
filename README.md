# Stock Sentiment Analyst

A simple sentiment analysis web app for stock-related text.

## What it does

- Trains a text sentiment model using `stock_data.csv`
- Exposes a FastAPI endpoint at `/predict`
- Serves a static web UI under `static/`
- Accepts user lines of text and returns positive/negative sentiment plus a summary

## Run locally

1. Activate your virtual environment:
   - PowerShell: `& .\venv\Scripts\Activate.ps1`
   - CMD: `.\venv\Scripts\activate.bat`

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Train the model:
   ```bash
   python train.py
   ```

4. Start the API:
   ```bash
   python main.py
   ```

5. Open in browser:
   - `http://localhost:10000/`

## Files

- `train.py` - loads data, trains an SVM model, evaluates on a validation split, and saves `model.pkl` + `vectorizer.pkl`
- `main.py` - FastAPI app, static site, prediction endpoint, and health check
- `static/` - HTML/CSS/JS frontend
- `stock_data.csv` - dataset used for training
- `requirements.txt` - Python dependencies

## Improvements included

- frontend now uses relative `/predict` API calls for local use
- training now includes train/test splitting and validation metrics
- API adds request validation and a `/health` endpoint
- `requirements.txt` is rewritten as UTF-8

## Next improvements

- add unit tests for prediction and API behavior
- add Docker support for deployment
- add better text preprocessing and alternate models
- add a `data/` and `models/` folder structure
