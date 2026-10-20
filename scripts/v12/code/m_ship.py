import math, warnings
warnings.filterwarnings("ignore", message=".*httpx.*")
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

MODEL_VERSION = "churn-gbm@3"                      # in real life: resolved from the model registry

class Features(BaseModel):
    tenure_months: int = Field(ge=0, le=600)
    monthly_spend: float = Field(ge=0)
    support_tickets_90d: int = Field(ge=0)

class Prediction(BaseModel):
    churn_probability: float
    model_version: str

def predict(f: Features) -> float:                  # stand-in for model.predict_proba
    z = -1.5 - 0.04 * f.tenure_months + 0.01 * f.monthly_spend + 0.6 * f.support_tickets_90d
    return 1 / (1 + math.exp(-z))

app = FastAPI(title="churn-service")
@app.get("/health")
def health():
    return {"status": "ok", "model_version": MODEL_VERSION}

@app.post("/predict", response_model=Prediction)
def post_predict(f: Features):
    return Prediction(churn_probability=round(predict(f), 4), model_version=MODEL_VERSION)

client = TestClient(app)                            # the same calls a CI test would make
print(client.get("/health").json())
print(client.post("/predict", json={"tenure_months": 3, "monthly_spend": 80, "support_tickets_90d": 4}).json())
print("bad input ->", client.post("/predict", json={"tenure_months": -1, "monthly_spend": 80, "support_tickets_90d": 0}).status_code)

# Drift check: Population Stability Index between training and live feature distributions
def psi(expected, actual, edges):
    def frac(xs, lo, hi): return max(sum(lo <= x < hi for x in xs) / len(xs), 1e-4)
    return sum((frac(actual, lo, hi) - frac(expected, lo, hi)) * math.log(frac(actual, lo, hi) / frac(expected, lo, hi))
               for lo, hi in zip(edges[:-1], edges[1:]))
train_tenure = [i % 60 for i in range(1000)]                 # spread over 0-59 months
live_tenure = [i % 24 for i in range(1000)]                  # a promo brought in many newer customers
edges = [0, 6, 12, 24, 36, 48, 61]
score = psi(train_tenure, live_tenure, edges)
print(f"PSI={score:.2f} ->", "ALERT: investigate / consider retraining" if score > 0.25 else "stable")
