from backend.app.services.analysis_service import analyze_logs


records = [

    {
        "service": "ssh",
        "timestamp": "2026-12-18T10:00:00Z",
        "raw_log": "Failed password for root from 192.168.1.10 port 22 ssh2"
    },

    {
        "service": "ssh",
        "timestamp": "2026-12-18T10:00:10Z",
        "raw_log": "Failed password for root from 192.168.1.10 port 22 ssh2"
    },

    {
        "service": "ssh",
        "timestamp": "2026-12-18T10:00:20Z",
        "raw_log": "Failed password for admin from 192.168.1.10 port 22 ssh2"
    },

    {
        "service": "ssh",
        "timestamp": "2026-12-18T10:00:30Z",
        "raw_log": "Failed password for root from 192.168.1.10 port 22 ssh2"
    },

    {
        "service": "ssh",
        "timestamp": "2026-12-18T10:00:40Z",
        "raw_log": "Failed password for root from 192.168.1.10 port 22 ssh2"
    },

    {
        "service": "ssh",
        "timestamp": "2026-12-18T10:00:50Z",
        "raw_log": "Accepted password for root from 192.168.1.10 port 22 ssh2"
    }

]


if __name__ == "__main__":

    result = analyze_logs(records)

    print("\nDETECTION ALERTS")

    for alert in result["alerts"]:
        print(alert)

    print("\nRISK ASSESSMENT")
    print(result["risk_assessment"])

    print("\nMITRE MAPPING")
    print(result["mitre_candidates"])

    print("\nRECOMMENDATIONS")
    print(result["recommendations"])

    print("\nESCALATION")
    print(result["escalation"])
