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


# @app.get("/results")
# async def get_results():
#     csv_path = os.path.join(os.path.dirname(__file__), '..', 'data', 'nginx_logs.csv')
#     csv_path = os.path.abspath(csv_path)

#     df = pd.read_csv(csv_path)  # ✅ FIXED

#     df["status"] = pd.to_numeric(df["status"], errors="coerce")
#     df["size"] = pd.to_numeric(df["size"], errors="coerce")

#     df = df.fillna(0)

#     features = df[EXPECTED_FEATURES]

#     preds = model.predict(features)

#     # Restore method
#     df["method"] = df["method_original"]

#     df["anomaly"] = preds == -1

#     return df.head(100).to_dict(orient="records")








