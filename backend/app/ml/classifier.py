from pathlib import Path
from typing import Any, Dict, List, Optional
import joblib
import pandas as pd

MODEL_VERSION = "rf-baseline-v1.0"
FEATURE_SCHEMA_VERSION = "features-v1.0"
EXPECTED_FEATURES = [
    "ssh_failed_count",
    "ssh_success_count",
    "http_404_count",
    "http_login_failed_count",
    "ftp_failed_count",
    "sensitive_path_count",
    "suspicious_cmd_count",
]


def load_model_artifact(model_path: Optional[str] = None):
    if not model_path:
        return None
    path = Path(model_path)
    if not path.exists():
        return None
    return joblib.load(path)


def predict_behaviour(
    feature_rows: List[Dict[str, Any]],
    model_path: Optional[str] = None,
) -> Dict[str, Any]:
    model = load_model_artifact(model_path)

    if model is None:
        return {
            "label": "unavailable",
            "class_scores": {},
            "model_name": "random_forest",
            "model_version": MODEL_VERSION,
            "feature_schema_version": FEATURE_SCHEMA_VERSION,
            "status": "unavailable",
            "limitations": "No validated Random Forest artifact loaded; ML inference unavailable.",
        }

    df = pd.DataFrame(feature_rows)
    for col in EXPECTED_FEATURES:
        if col not in df.columns:
            df[col] = 0
    X = df[EXPECTED_FEATURES].fillna(0)

    preds = model.predict(X)
    label = str(preds[-1]) if len(preds) else "unknown"

    class_scores: Dict[str, float] = {}
    if hasattr(model, "predict_proba"):
        probs = model.predict_proba(X)[-1]
        classes = [str(c) for c in getattr(model, "classes_", [])]
        class_scores = {c: float(p) for c, p in zip(classes, probs)}

    return {
        "label": label,
        "class_scores": class_scores,
        "model_name": "random_forest",
        "model_version": MODEL_VERSION,
        "feature_schema_version": FEATURE_SCHEMA_VERSION,
        "status": "predicted",
        "limitations": "Evaluated only on loaded artifact; verify dataset provenance before demo claims.",
    }
