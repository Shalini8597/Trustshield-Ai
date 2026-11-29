from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="TrustShield AI - Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Transaction(BaseModel):
    amount: float
    location: str
    device: str
    time: str

@app.get("/")
def read_root():
    return {"message": "TrustShield AI Backend Working!", "owner": "Shalini"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/check-transaction")
def check_transaction(tx: Transaction):
    score = 10
    reasons = []

    if tx.amount > 50000:
        score += 40
        reasons.append("High amount")

    if tx.location.lower() not in ["chennai", "coimbatore", "madurai"]:
        score += 25
        reasons.append("Unusual location")

    if tx.device.lower() not in ["iphone", "android", "laptop"]:
        score += 15
        reasons.append("Unknown device")

    if score >= 70:
        result = "FRAUD"
    elif score >= 40:
        result = "SUSPICIOUS"
    else:
        result = "SAFE"

    return {
        "result": result,
        "risk_score": score,
        "reasons": reasons,
        "transaction": tx
    }