from pydantic import BaseModel, Field
from typing import Dict, List


class SensoryWeights(BaseModel):
    time: float = 1.0
    noise: float = 2.5
    flicker: float = 2.0
    crowd: float = 1.8


class SensoryProfile(BaseModel):
    max_dba: float = Field(default=65.0, ge=30.0, le=110.0)
    max_flicker_pct: float = Field(default=10.0, ge=0.0, le=100.0)
    weights: SensoryWeights = SensoryWeights()


class RouteRequest(BaseModel):
    origin: str
    destination: str
    sensory_profile: SensoryProfile


class BiometricSample(BaseModel):
    hrv_rmssd: float
    eda_us: float
    dba: float
    flicker_pct: float


class RouteResponse(BaseModel):
    nodes: List[str]
    estimated_time_min: int
    avg_dba: float
    avg_flicker_pct: float
    solver: str
    sensory_load_score: float
