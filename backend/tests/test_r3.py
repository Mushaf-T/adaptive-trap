from backend.app.services.analysis_service import analyze_logs


def test_ssh_brute_force_detection():

    records = []

    for i in range(6):

        records.append({
            "service": "ssh",
            "timestamp": f"2026-12-18T10:00:{i:02d}Z",
            "raw_log": (
                "Failed password for root "
                "from 192.168.1.10 port 22 ssh2"
            )
        })

    result = analyze_logs(records)

    assert len(result["events"]) == 6

    assert any(
        alert["rule_id"] == "DET-001"
        for alert in result["alerts"]
    )


def test_invalid_log_is_rejected():

    records = [
        {
            "service": "ssh",
            "timestamp": "2026-12-18T10:00:00Z",
            "raw_log": "This is not a valid SSH log"
        }
    ]

    result = analyze_logs(records)

    assert len(result["events"]) == 0

    assert len(result["rejected_records"]) == 1


def test_risk_score_is_bounded():

    records = []

    for i in range(6):

        records.append({
            "service": "ssh",
            "timestamp": f"2026-12-18T10:00:{i:02d}Z",
            "raw_log": (
                "Failed password for root "
                "from 192.168.1.10 port 22 ssh2"
            )
        })

    result = analyze_logs(records)

    score = result["risk_assessment"]["score"]

    assert 0 <= score <= 100


def test_escalation_is_simulated():

    result = analyze_logs([])

    assert result["escalation"]["simulated"] is True
