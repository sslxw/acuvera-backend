from pydantic import BaseModel
from typing import List, Dict, Any

class Score(BaseModel):
    label: str
    score: float

class PredictionResponse(BaseModel):
    top1: Score
    topk: List[Score]
    latency_ms: float
    reasoning: str | None = None

class PredictionRequest(BaseModel):
    # Not used (we use multipart), but keep for future
    image_base64: str | None = None

class LabelCorrection(BaseModel):
    original_label: str
    corrected_label: str
    topk: List[Score]

class MetricsResponse(BaseModel):
    total: int
    per_class: Dict[str, int]
    corrections: int
    accuracy_estimate: float
    avg_latency_ms: float
    last_n: List[PredictionResponse]

class ExportBlob(BaseModel):
    data: Dict[str, Any]
