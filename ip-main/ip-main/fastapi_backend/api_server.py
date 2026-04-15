import joblib
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Dict
import pandas as pd
import os
from fastapi.middleware.cors import CORSMiddleware
from fastapi_backend.database import SessionLocal
from fastapi_backend.models import Log

class Features(BaseModel):
    features: List[Dict[str, int]]

class Feature(BaseModel):
    feature: Dict[str,int]

model_path = os.path.join(os.path.dirname(__file__),'..','data','model.pkl')
model_path = os.path.abspath(model_path)

EXPECTED_FEATURES = ["status", "size", "method", "path", "user_agent", "hour_of_day"]

model = joblib.load(model_path)
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    return {"message":"server is running live"}

@app.post("/predict")
async def predict(input: Features):
    df = pd.DataFrame(input.features)
    df = df.astype("int")
    df = df[EXPECTED_FEATURES]
    preds = model.predict(df)
    results = [{"anomaly": bool(pred == -1)} for pred in preds]

    print(results)

    return results

@app.post("/predict_one")
async def predict(input: Feature):
    df = pd.DataFrame([input.feature])
    df = df.astype("int")
    df = df[EXPECTED_FEATURES]
    preds = model.predict(df)
    results = [{"anomaly": bool(pred == -1)} for pred in preds]

    print(results)

    return results


@app.get("/results")
async def get_results():
    db = SessionLocal()

    logs = db.query(Log).all()

    result = []
    for log in logs:
        result.append({
            "status": log.status,
            "size": log.size,
            "method": log.method,
            "anomaly": bool(log.anomaly)
        })

    db.close()

    return result

import subprocess
import os

@app.get("/run-detection")
async def run_detection():
    try:
        base_dir = os.path.dirname(__file__)

        parse_path = os.path.abspath(os.path.join(base_dir, "..", "data", "parse_logs.py"))
        process_path = os.path.abspath(os.path.join(base_dir, "..", "data", "process_csv.py"))

        python_path = r"C:\Users\Khushi Chudasama\Downloads\Main_Project\ip-main\ip-main\venv\Scripts\python.exe"

        parse = subprocess.run(
            [python_path, parse_path],
            capture_output=True,
            text=True
        )

        process = subprocess.run(
            [python_path, process_path],
            capture_output=True,
            text=True
        )

        return {
            "status": "success",
            "parse_stdout": parse.stdout,
            "parse_error": parse.stderr,
            "process_stdout": process.stdout,
            "process_error": process.stderr
        }

    except Exception as e:
        return {"status": "error", "message": str(e)}