import os
import joblib
import pandas as pd
from detection.rules import SQL_PATTERNS, SENSITIVE_PATHS

MODEL_PATH = "detection/model.pkl"
FEATURES = [
    "service_type",
    "failed_login_count",
    "request_rate",
    "unique_paths_count",
    "has_sql_keyword",
    "has_sensitive_path",
    "payload_length",
]


def predict_attack(event: dict) -> dict:
    if not os.path.exists(MODEL_PATH):
        return {
            "attack_category": "Unavailable",
            "confidence": 0.0,
            "model_available": False,
        }

    model = joblib.load(MODEL_PATH)
    combined = f"{event['path']} {event['payload']}"
    row = pd.DataFrame([{
        "service_type": 0 if event["service"] == "ssh" else 1,
        "failed_login_count": event["failed_login_count"],
        "request_rate": event["request_rate"],
        "unique_paths_count": event["unique_paths_count"],
        "has_sql_keyword": 1 if SQL_PATTERNS.search(combined) else 0,
        "has_sensitive_path": 1 if any(p in event["path"].lower() for p in SENSITIVE_PATHS) else 0,
        "payload_length": len(event["payload"]),
    }], columns=FEATURES)

    pred = model.predict(row)[0]
    probs = model.predict_proba(row)[0]
    confidence = round(float(max(probs)), 2)

    return {
        "attack_category": str(pred),
        "confidence": confidence,
        "model_available": True,
    }
