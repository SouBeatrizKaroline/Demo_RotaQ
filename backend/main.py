from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from models.schemas import RouteRequest, BiometricSample
from quantum.qaoa_router import solve_sensory_route
from quantum.qsvm_overload import SensoryOverloadPredictor

app = FastAPI(title="RotaQ Quantum API", version="1.0.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

predictor = SensoryOverloadPredictor()


@app.get("/health")
def health():
    return {"status": "ok", "engine": "Qiskit QAOA + QSVM"}


@app.post("/v1/routes/optimize")
def optimize_route(req: RouteRequest):
    w = req.sensory_profile.weights
    result = solve_sensory_route(w_t=w.time, w_db=w.noise, w_fl=w.flicker)
    return {"recommended_route": result}


@app.post("/v1/biometrics/predict")
def predict_overload(sample: BiometricSample):
    return predictor.predict(
        hrv_rmssd=sample.hrv_rmssd,
        eda_us=sample.eda_us,
        dba=sample.dba,
        flicker_pct=sample.flicker_pct,
    )
