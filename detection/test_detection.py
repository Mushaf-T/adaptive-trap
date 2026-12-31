from detection.engine import analyze_event


def test_ssh_brute_force():
    log = {
        "event_id": "evt-01",
        "timestamp": "2026-12-31T18:00:00Z",
        "source_ip": "10.0.0.99",
        "service": "ssh",
        "username": "admin",
        "failed_login_count": 8,
    }
    res = analyze_event(log)
    assert "RULE_01_SSH_BRUTE_FORCE" in res["triggered_rules"]
    assert "RULE_02_INVALID_USER_ENUM" in res["triggered_rules"]
    assert 0 <= res["risk_score"] <= 100
    assert res["reason"] != ""


def test_sql_injection():
    log = {
        "event_id": "evt-02",
        "timestamp": "2026-12-31T18:05:00Z",
        "source_ip": "192.168.1.50",
        "service": "web",
        "path": "/login",
        "payload": "' OR 1=1 --",
    }
    res = analyze_event(log)
    assert "RULE_03_SQL_INJECTION" in res["triggered_rules"]
    assert res["risk_level"] in ("MEDIUM", "HIGH")


def test_path_scanning():
    log = {
        "event_id": "evt-03",
        "timestamp": "2026-12-31T18:10:00Z",
        "source_ip": "172.16.0.5",
        "service": "web",
        "path": "/.env",
        "request_rate": 15,
        "unique_paths_count": 8,
    }
    res = analyze_event(log)
    assert "RULE_04_PATH_SCANNING" in res["triggered_rules"]
    assert "RULE_05_HIGH_REQUEST_RATE" in res["triggered_rules"]
