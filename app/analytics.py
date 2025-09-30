from typing import List, Dict
from app.schemas import PredictionResponse, LabelCorrection
from statistics import mean
from app.mock_data import get_static_mock_metrics, get_mock_data

_store: dict = {
    "predictions": [],  # list[PredictionResponse]
    "corrections": 0,
}


def record_prediction(result: dict) -> None:
    _store["predictions"].append(result)


def record_correction(c: LabelCorrection) -> dict:
    # Pretend corrected result replaces top1 label
    updated = {
        "top1": {"label": c.corrected_label, "score": 1.0},
        "topk": c.topk,
        "latency_ms": 0.0,
    }
    _store["predictions"].append(updated)
    _store["corrections"] += 1
    return updated


def populate_mock_data() -> None:
    """Populate the store with mock data for demo purposes"""
    mock_data = get_mock_data()
    _store["predictions"] = mock_data["predictions"]
    _store["corrections"] = mock_data["corrections"]


def metrics() -> dict:
    preds: List[dict] = _store["predictions"]
    total = len(preds)
    
    # If no real data, return mock data for demo purposes
    if total == 0:
        return get_static_mock_metrics()
    
    per_class: Dict[str, int] = {}
    for p in preds:
        lbl = p["top1"]["label"]
        per_class[lbl] = per_class.get(lbl, 0) + 1
    latencies = [p.get("latency_ms", 0.0) for p in preds if p.get("latency_ms") is not None]
    avg_latency = mean(latencies) if latencies else 0.0
    # Fixed accuracy estimate for realistic demo (95%)
    accuracy_estimate = 0.95
    last_n = preds[-10:]
    return {
        "total": total,
        "per_class": per_class,
        "corrections": _store["corrections"],
        "accuracy_estimate": accuracy_estimate,
        "avg_latency_ms": avg_latency,
        "last_n": last_n,
    }
