import re

COMMON_INVALID_USERS = {"root", "admin", "test", "ubuntu", "guest", "oracle"}
SENSITIVE_PATHS = ("/.env", "/admin", "/backup", "/wp-login.php", "/config", "/.git")
SQL_PATTERNS = re.compile(r"('|\bOR\b\s+1=1|\bUNION\b\s+\bSELECT\b|--|\bDROP\b\s+\bTABLE\b)", re.IGNORECASE)
CMD_PATTERNS = re.compile(r"(;|&&|\|\||cat\s+/etc/passwd|whoami|id\b|curl\s+|wget\s+)", re.IGNORECASE)
XSS_PATTERNS = re.compile(r"(<script>|onerror=|onload=|javascript:)", re.IGNORECASE)


def evaluate_rules(event: dict) -> list[dict]:
    """Run all 7 deterministic rule-based detection scenarios."""
    triggered = []
    combined_input = f"{event['path']} {event['payload']}"

    # 1. SSH Brute Force
    if event["service"] == "ssh" and event["failed_login_count"] >= 5:
        triggered.append({
            "rule_id": "RULE_01_SSH_BRUTE_FORCE",
            "reason": f"{event['failed_login_count']} failed SSH login attempts from {event['source_ip']}.",
        })

    # 2. Invalid / Common Username Enumeration
    if event["service"] == "ssh" and event["username"].lower() in COMMON_INVALID_USERS:
        triggered.append({
            "rule_id": "RULE_02_INVALID_USER_ENUM",
            "reason": f"Login attempt using common/privileged username '{event['username']}'.",
        })

    # 3. SQL Injection
    if SQL_PATTERNS.search(combined_input):
        triggered.append({
            "rule_id": "RULE_03_SQL_INJECTION",
            "reason": f"SQL injection pattern detected in input: '{combined_input.strip()}'.",
        })

    # 4. Sensitive Path Scanning
    if any(p in event["path"].lower() for p in SENSITIVE_PATHS):
        triggered.append({
            "rule_id": "RULE_04_PATH_SCANNING",
            "reason": f"Request targeted sensitive path '{event['path']}'.",
        })

    # 5. High Web Request Rate / Recon Burst
    if event["service"] == "web" and (event["request_rate"] >= 10 or event["unique_paths_count"] >= 5):
        triggered.append({
            "rule_id": "RULE_05_HIGH_REQUEST_RATE",
            "reason": f"High request rate ({event['request_rate']}/min) across {event['unique_paths_count']} unique paths.",
        })

    # 6. Command Injection
    if CMD_PATTERNS.search(combined_input):
        triggered.append({
            "rule_id": "RULE_06_COMMAND_INJECTION",
            "reason": f"Command injection pattern detected in input: '{combined_input.strip()}'.",
        })

    # 7. XSS Attempt
    if XSS_PATTERNS.search(combined_input):
        triggered.append({
            "rule_id": "RULE_07_XSS_ATTEMPT",
            "reason": f"Cross-site scripting (XSS) pattern detected in input: '{combined_input.strip()}'.",
        })

    return triggered
