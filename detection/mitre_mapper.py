RULE_TO_MITRE = {
    "RULE_01_SSH_BRUTE_FORCE": {"technique_id": "T1110", "technique_name": "Brute Force", "tactic": "Credential Access"},
    "RULE_02_INVALID_USER_ENUM": {"technique_id": "T1087", "technique_name": "Account Discovery", "tactic": "Discovery"},
    "RULE_03_SQL_INJECTION": {"technique_id": "T1190", "technique_name": "Exploit Public-Facing Application", "tactic": "Initial Access"},
    "RULE_04_PATH_SCANNING": {"technique_id": "T1595", "technique_name": "Active Scanning", "tactic": "Reconnaissance"},
    "RULE_05_HIGH_REQUEST_RATE": {"technique_id": "T1595", "technique_name": "Active Scanning", "tactic": "Reconnaissance"},
    "RULE_06_COMMAND_INJECTION": {"technique_id": "T1059", "technique_name": "Command and Scripting Interpreter", "tactic": "Execution"},
    "RULE_07_XSS_ATTEMPT": {"technique_id": "T1059.007", "technique_name": "JavaScript", "tactic": "Execution"},
}

ML_TO_MITRE = {
    "Brute Force": {"technique_id": "T1110", "technique_name": "Brute Force", "tactic": "Credential Access"},
    "SQL Injection": {"technique_id": "T1190", "technique_name": "Exploit Public-Facing Application", "tactic": "Initial Access"},
    "Scanning": {"technique_id": "T1595", "technique_name": "Active Scanning", "tactic": "Reconnaissance"},
}


def map_mitre_candidates(rule_ids: list[str], ml_category: str) -> list[dict]:
    seen = set()
    candidates = []
    for rid in rule_ids:
        if rid in RULE_TO_MITRE and RULE_TO_MITRE[rid]["technique_id"] not in seen:
            item = RULE_TO_MITRE[rid]
            candidates.append(item)
            seen.add(item["technique_id"])
    if ml_category in ML_TO_MITRE and ML_TO_MITRE[ml_category]["technique_id"] not in seen:
        candidates.append(ML_TO_MITRE[ml_category])
    return candidates
