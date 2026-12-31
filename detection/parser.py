def parse_log(raw_log: dict) -> dict:
    """Validate and normalize incoming SSH/Web JSON log."""
    if not isinstance(raw_log, dict):
        raise ValueError("Log must be a dictionary.")

    service = str(raw_log.get("service", "")).lower().strip()
    if service not in ("ssh", "http", "web"):
        raise ValueError(f"Unsupported service: {service}")

    return {
        "event_id": str(raw_log.get("event_id", "evt-unknown")),
        "timestamp": str(raw_log.get("timestamp", "")),
        "source_ip": str(raw_log.get("source_ip", "0.0.0.0")),
        "service": "web" if service == "http" else service,
        "username": str(raw_log.get("username", "")),
        "status": str(raw_log.get("status", "")),
        "failed_login_count": int(raw_log.get("failed_login_count", 0)),
        "request_rate": int(raw_log.get("request_rate", 1)),
        "unique_paths_count": int(raw_log.get("unique_paths_count", 1)),
        "path": str(raw_log.get("path", "")),
        "payload": str(raw_log.get("payload", "")),
    }
