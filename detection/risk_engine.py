def calculate_risk(triggered_rules: list[dict], ml_prediction: dict) -> tuple[int, str, str]:
    """Calculate risk score (0-100), risk level, and simulated escalation decision."""
    score = len(triggered_rules) * 25

    rule_ids = {r["rule_id"] for r in triggered_rules}
    if "RULE_03_SQL_INJECTION" in rule_ids or "RULE_06_COMMAND_INJECTION" in rule_ids:
        score += 20

    if ml_prediction.get("model_available") and ml_prediction.get("attack_category") not in ("Benign", "Unavailable"):
        score += int(30 * ml_prediction.get("confidence", 0.0))

    score = max(0, min(100, score))

    if score >= 70:
        return score, "HIGH", "ESCALATE_SIMULATED"
    elif score >= 30:
        return score, "MEDIUM", "MONITOR_SIMULATED"
    else:
        return score, "LOW", "LOG_ONLY"
