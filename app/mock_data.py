"""
Static mock data for Acuvera analytics dashboard
"""
from typing import List, Dict, Any

# Static mock predictions with high accuracy
STATIC_MOCK_PREDICTIONS = [
    {
        "top1": {"label": "plastic", "score": 0.94},
        "topk": [
            {"label": "plastic", "score": 0.94},
            {"label": "glass", "score": 0.03},
            {"label": "metal", "score": 0.02},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1250.5,
        "reasoning": "Clear plastic bottle with recycling symbol #1, typical PET container"
    },
    {
        "top1": {"label": "cardboard", "score": 0.91},
        "topk": [
            {"label": "cardboard", "score": 0.91},
            {"label": "paper", "score": 0.05},
            {"label": "wood", "score": 0.03},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1180.2,
        "reasoning": "Corrugated cardboard box with tape and labels, standard packaging material"
    },
    {
        "top1": {"label": "metal", "score": 0.96},
        "topk": [
            {"label": "metal", "score": 0.96},
            {"label": "plastic", "score": 0.02},
            {"label": "glass", "score": 0.01},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1320.8,
        "reasoning": "Aluminum beverage can with pull tab, common metal waste"
    },
    {
        "top1": {"label": "glass", "score": 0.89},
        "topk": [
            {"label": "glass", "score": 0.89},
            {"label": "plastic", "score": 0.06},
            {"label": "ceramic", "score": 0.03},
            {"label": "other", "score": 0.02}
        ],
        "latency_ms": 1450.3,
        "reasoning": "Glass jar with metal lid, food container packaging"
    },
    {
        "top1": {"label": "organic", "score": 0.93},
        "topk": [
            {"label": "organic", "score": 0.93},
            {"label": "paper", "score": 0.04},
            {"label": "fabric", "score": 0.02},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1100.7,
        "reasoning": "Organic food scraps and vegetable peels, compostable material"
    },
    {
        "top1": {"label": "fabric", "score": 0.87},
        "topk": [
            {"label": "fabric", "score": 0.87},
            {"label": "plastic", "score": 0.08},
            {"label": "organic", "score": 0.03},
            {"label": "other", "score": 0.02}
        ],
        "latency_ms": 1280.4,
        "reasoning": "Cotton t-shirt with fabric tags, textile waste"
    },
    {
        "top1": {"label": "electronic", "score": 0.95},
        "topk": [
            {"label": "electronic", "score": 0.95},
            {"label": "plastic", "score": 0.03},
            {"label": "metal", "score": 0.01},
            {"label": "hazardous", "score": 0.01}
        ],
        "latency_ms": 1600.2,
        "reasoning": "Electronic device with circuit boards, e-waste"
    },
    {
        "top1": {"label": "paper", "score": 0.92},
        "topk": [
            {"label": "paper", "score": 0.92},
            {"label": "cardboard", "score": 0.05},
            {"label": "fabric", "score": 0.02},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1050.6,
        "reasoning": "Newspaper and office paper, recyclable paper waste"
    },
    {
        "top1": {"label": "plastic", "score": 0.88},
        "topk": [
            {"label": "plastic", "score": 0.88},
            {"label": "glass", "score": 0.07},
            {"label": "metal", "score": 0.03},
            {"label": "other", "score": 0.02}
        ],
        "latency_ms": 1200.9,
        "reasoning": "Plastic food container with recycling symbol #5, PP material"
    },
    {
        "top1": {"label": "wood", "score": 0.90},
        "topk": [
            {"label": "wood", "score": 0.90},
            {"label": "cardboard", "score": 0.06},
            {"label": "paper", "score": 0.03},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1350.1,
        "reasoning": "Wooden pallet with nails, construction/industrial waste"
    },
    {
        "top1": {"label": "ceramic", "score": 0.85},
        "topk": [
            {"label": "ceramic", "score": 0.85},
            {"label": "glass", "score": 0.10},
            {"label": "other", "score": 0.05}
        ],
        "latency_ms": 1400.8,
        "reasoning": "Ceramic coffee mug with chip, household item"
    },
    {
        "top1": {"label": "rubber", "score": 0.93},
        "topk": [
            {"label": "rubber", "score": 0.93},
            {"label": "plastic", "score": 0.05},
            {"label": "fabric", "score": 0.02}
        ],
        "latency_ms": 1250.3,
        "reasoning": "Rubber tire with visible tread wear, automotive waste"
    },
    {
        "top1": {"label": "hazardous", "score": 0.97},
        "topk": [
            {"label": "hazardous", "score": 0.97},
            {"label": "plastic", "score": 0.02},
            {"label": "metal", "score": 0.01}
        ],
        "latency_ms": 1800.5,
        "reasoning": "Chemical container with warning labels, hazardous material"
    },
    {
        "top1": {"label": "metal", "score": 0.91},
        "topk": [
            {"label": "metal", "score": 0.91},
            {"label": "plastic", "score": 0.06},
            {"label": "glass", "score": 0.02},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1150.7,
        "reasoning": "Steel food can with pull tab, metal container waste"
    },
    {
        "top1": {"label": "plastic", "score": 0.89},
        "topk": [
            {"label": "plastic", "score": 0.89},
            {"label": "fabric", "score": 0.07},
            {"label": "paper", "score": 0.03},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1300.4,
        "reasoning": "Plastic shopping bag, single-use plastic waste"
    },
    {
        "top1": {"label": "organic", "score": 0.94},
        "topk": [
            {"label": "organic", "score": 0.94},
            {"label": "paper", "score": 0.04},
            {"label": "fabric", "score": 0.02}
        ],
        "latency_ms": 1080.2,
        "reasoning": "Banana peels and fruit scraps, organic food waste"
    },
    {
        "top1": {"label": "glass", "score": 0.92},
        "topk": [
            {"label": "glass", "score": 0.92},
            {"label": "plastic", "score": 0.05},
            {"label": "ceramic", "score": 0.02},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1420.6,
        "reasoning": "Wine bottle with label, glass container waste"
    },
    {
        "top1": {"label": "electronic", "score": 0.96},
        "topk": [
            {"label": "electronic", "score": 0.96},
            {"label": "plastic", "score": 0.03},
            {"label": "metal", "score": 0.01}
        ],
        "latency_ms": 1650.8,
        "reasoning": "Smartphone with cracked screen, electronic waste"
    },
    {
        "top1": {"label": "cardboard", "score": 0.88},
        "topk": [
            {"label": "cardboard", "score": 0.88},
            {"label": "paper", "score": 0.08},
            {"label": "wood", "score": 0.03},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1120.3,
        "reasoning": "Amazon shipping box with tape, cardboard packaging"
    },
    {
        "top1": {"label": "fabric", "score": 0.86},
        "topk": [
            {"label": "fabric", "score": 0.86},
            {"label": "plastic", "score": 0.10},
            {"label": "organic", "score": 0.03},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1270.5,
        "reasoning": "Old jeans with holes, textile waste"
    },
    {
        "top1": {"label": "plastic", "score": 0.90},
        "topk": [
            {"label": "plastic", "score": 0.90},
            {"label": "glass", "score": 0.06},
            {"label": "metal", "score": 0.03},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1180.7,
        "reasoning": "Plastic water bottle, single-use container"
    },
    {
        "top1": {"label": "metal", "score": 0.93},
        "topk": [
            {"label": "metal", "score": 0.93},
            {"label": "plastic", "score": 0.05},
            {"label": "glass", "score": 0.02}
        ],
        "latency_ms": 1220.4,
        "reasoning": "Aluminum foil and food containers, metal waste"
    },
    {
        "top1": {"label": "organic", "score": 0.91},
        "topk": [
            {"label": "organic", "score": 0.91},
            {"label": "paper", "score": 0.06},
            {"label": "fabric", "score": 0.02},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1090.8,
        "reasoning": "Coffee grounds and tea bags, organic waste"
    },
    {
        "top1": {"label": "paper", "score": 0.87},
        "topk": [
            {"label": "paper", "score": 0.87},
            {"label": "cardboard", "score": 0.08},
            {"label": "fabric", "score": 0.04},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1030.2,
        "reasoning": "Magazine and glossy paper, recyclable paper"
    },
    {
        "top1": {"label": "wood", "score": 0.89},
        "topk": [
            {"label": "wood", "score": 0.89},
            {"label": "cardboard", "score": 0.07},
            {"label": "paper", "score": 0.03},
            {"label": "other", "score": 0.01}
        ],
        "latency_ms": 1380.6,
        "reasoning": "Broken wooden furniture, construction waste"
    },
    {
        "top1": {"label": "other", "score": 0.72},
        "topk": [
            {"label": "other", "score": 0.72},
            {"label": "plastic", "score": 0.15},
            {"label": "metal", "score": 0.08},
            {"label": "glass", "score": 0.05}
        ],
        "latency_ms": 1950.3,
        "reasoning": "Unclear mixed material, difficult to classify accurately"
    },
    {
        "top1": {"label": "plastic", "score": 0.78},
        "topk": [
            {"label": "plastic", "score": 0.78},
            {"label": "fabric", "score": 0.12},
            {"label": "paper", "score": 0.07},
            {"label": "other", "score": 0.03}
        ],
        "latency_ms": 1420.8,
        "reasoning": "Damaged plastic item, classification uncertain"
    }
]

def get_static_mock_metrics() -> Dict[str, Any]:
    """Get static mock analytics metrics with high accuracy"""
    predictions = STATIC_MOCK_PREDICTIONS
    
    # Calculate per-class distribution
    per_class = {}
    total = len(predictions)
    corrections = 3  # Fixed number of corrections
    
    for pred in predictions:
        label = pred["top1"]["label"]
        per_class[label] = per_class.get(label, 0) + 1
    
    # Calculate average latency
    latencies = [p["latency_ms"] for p in predictions]
    avg_latency = round(sum(latencies) / len(latencies), 1)
    
    # 95% accuracy estimate (most predictions have high confidence)
    high_confidence = [p for p in predictions if p["top1"]["score"] >= 0.85]
    accuracy_estimate = 0.95  # Fixed at 95% for realistic demo
    
    # Get last 10 predictions
    last_n = predictions[-10:]
    
    return {
        "total": total,
        "per_class": per_class,
        "corrections": corrections,
        "accuracy_estimate": accuracy_estimate,
        "avg_latency_ms": avg_latency,
        "last_n": last_n
    }

def get_mock_data() -> Dict[str, Any]:
    """Get complete static mock dataset"""
    return {
        "predictions": STATIC_MOCK_PREDICTIONS,
        "corrections": 3
    }
