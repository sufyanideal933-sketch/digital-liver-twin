from fastapi import FastAPI
from liver_core.liver_state import LiverTwin
from liver_core.drug import Drug
from ai_engine.liver_ai import LiverAI

app = FastAPI(
    title="Digital Liver Twin",
    description="AI-powered liver drug simulation platform",
    version="0.1"
)

@app.get("/")
def home():
    return {
        "message": "Digital Liver Twin is running",
        "usage": "/simulate"
    }

@app.get("/simulate")
def simulate(
    condition: str = "healthy",
    dose_mg: float = 100,
    intrinsic_clearance: float = 60,
    hepatotoxicity_score: float = 70
):
    liver = LiverTwin()
    ai = LiverAI(liver)

    if condition != "healthy":
        ai.apply_condition(condition)

    drug = Drug(
        name="User_Drug",
        dose_mg=dose_mg,
        intrinsic_clearance=intrinsic_clearance,
        hepatotoxicity_score=hepatotoxicity_score
    )

    result = liver.metabolize_drug(drug)

    return {
        "condition": condition,
        "liver_state": ai.explain_state() if condition != "healthy" else "normal",
        "drug_result": result
    }
