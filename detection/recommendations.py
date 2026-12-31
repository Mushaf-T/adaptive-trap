RECOMMENDATION_MAP = {
    "RULE_01_SSH_BRUTE_FORCE": "Block source IP via firewall/fail2ban and enforce SSH key authentication.",
    "RULE_02_INVALID_USER_ENUM": "Disable root SSH login and restrict access to authorized users only.",
    "RULE_03_SQL_INJECTION": "Use parameterized queries/prepared statements and validate all user inputs.",
    "RULE_04_PATH_SCANNING": "Restrict access to sensitive endpoints and hide server version banners.",
    "RULE_05_HIGH_REQUEST_RATE": "Enable WAF rate-limiting and temporarily throttle suspicious IP addresses.",
    "RULE_06_COMMAND_INJECTION": "Sanitize shell inputs and avoid passing user data to OS commands.",
    "RULE_07_XSS_ATTEMPT": "Escape HTML outputs and apply a strict Content Security Policy (CSP).",
}


def get_recommendations(rule_ids: list[str], ml_category: str) -> list[str]:
    recs = [RECOMMENDATION_MAP[rid] for rid in rule_ids if rid in RECOMMENDATION_MAP]
    if not recs and ml_category != "Benign" and ml_category != "Unavailable":
        recs.append(f"Investigate activity flagged as {ml_category} and monitor source IP.")
    if not recs:
        recs.append("No immediate threat detected. Continue normal monitoring.")
    return list(dict.fromkeys(recs))
