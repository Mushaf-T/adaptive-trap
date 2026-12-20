from backend.app.parsers.log_parser import LogParser
from backend.app.services.reconstruction import SessionReconstructor
from backend.app.parsers.extractor import FeatureExtractor
from backend.app.services.detection_Rules import DetectionEngine
from backend.app.services.risk_engine import RiskEngine
from backend.app.utils_.Mapping_mitre import MitreMapper
from backend.app.services.policy_engine import PolicyEngine

class AnalysisService:

    def __init__(self):

        self.parser = LogParser()
        self.session_engine = SessionReconstructor()
        self.feature_engine = FeatureExtractor()
        self.detection_engine = DetectionEngine()
        self.risk_engine = RiskEngine()
        self.mitre_engine = MitreMapper()
        self.policy_engine = PolicyEngine()

    def analyze(self, records):

        events = []
        rejected = []

        for index, record in enumerate(records):

            try:
                event = self.parser.parse_record(
                    raw=record["raw_log"],
                    service=record["service"],
                    timestamp=record.get("timestamp")
                )

                events.append(event)

            except (ValueError, TypeError, KeyError) as error:

                rejected.append({
                    "record_index": index,
                    "reason": str(error)
                })

        sessions = self.session_engine.reconstruct(
            events
        )

        features = self.feature_engine.extract(
            sessions,
            events
        )

        alerts = self.detection_engine.detect(
            sessions,
            events
        )

        risk = self.risk_engine.calculate(
            alerts
        )

        mitre = self.mitre_engine.map_alerts(
            alerts
        )

        decisions = self.policy_engine.generate(
            alerts,
            risk
        )
        return {
            "events": [e if isinstance(e, dict) else vars(e) for e in events],
            "sessions": [s if isinstance(s, dict) else vars(s) for s in sessions],
            "features": [f if isinstance(f, dict) else vars(f) for f in features],
            "alerts": [a if isinstance(a, dict) else vars(a) for a in alerts],
            "risk_assessment": risk,
            "mitre_candidates": mitre,
            "recommendations": decisions["recommendations"],
            "escalation": decisions["escalation"],
            "rejected_records": rejected,
        }


def analyze_logs(records):

    service = AnalysisService()

    return service.analyze(records)
