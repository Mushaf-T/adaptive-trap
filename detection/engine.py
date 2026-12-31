from detection.parser import parse_log
from detection.rules import evaluate_rules
from detection.ml_model import predict_attack
from detection.risk_engine import calculate_risk
from detection.mitre_mapper import map_mitre_candidates
from detection.recommendations import get_recommendations


def analyze_event(raw_log: dict) -> dict:
    """Analyze a single SSH/Web log and return structured detection JSON."""
    event = parse_log(raw_log)
    triggered = evaluate_rules(event)
    rule_ids = [r["rule_id"] for r in triggered]

    ml_prediction = predict_attack(event)
    risk_score, risk_level, escalation_status = calculate_risk(triggered, ml_prediction)

    mitre = map_mitre_candidates(rule_ids, ml_prediction["attack_category"])
    recommendations = get_recommendations(rule_ids, ml_prediction["attack_category"])

    if triggered:
        reason = " | ".join(r["reason"] for r in triggered)
    elif ml_prediction["attack_category"] not in ("Benign", "Unavailable"):
        reason = f"ML classified activity as {ml_prediction['attack_category']} (confidence {ml_prediction['confidence']})."
    else:
        reason = "No suspicious rules triggered and activity appears benign."

    if rule_ids and ml_prediction["model_available"]:
        source = "rule_and_ml"
    elif rule_ids:
        source = "rule_only"
    elif ml_prediction["model_available"]:
        source = "ml_only"
    else:
        source = "none"

    return {
        "event_id": event["event_id"],
        "timestamp": event["timestamp"],
        "source_ip": event["source_ip"],
        "service": event["service"],
        "detection_source": source,
        "triggered_rules": rule_ids,
        "ml_prediction": ml_prediction,
        "risk_score": risk_score,
        "risk_level": risk_level,
        "escalation_status": escalation_status,
        "reason": reason,
        "mitre_candidates": mitre,
        "recommendations": recommendations,
    }
