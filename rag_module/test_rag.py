
import unittest
from unittest.mock import patch

from rag_engine import RAGEngine


class TestRAGEngine(unittest.TestCase):

    def setUp(self):
        self.rag = RAGEngine()

        # Prevent real Groq API calls during testing.
        self.rag._call_groq = lambda prompt, fallback: (
            "Mock AI explanation for testing."
        )

    def test_knowledge_retrieval(self):
        context = self.rag.retrieve_context("SSH Brute Force")

        self.assertIsInstance(context, str)
        self.assertTrue(context)

    def test_multiple_knowledge_results(self):
        context = self.rag.retrieve_context(
            "SSH brute force login attack",
            top_k=3
        )

        self.assertIsInstance(context, str)
        self.assertTrue(context)

    def test_threat_analysis(self):
        result = self.rag.analyze_threat({
            "threat_type": "SSH Brute Force",
            "risk_level": "High"
        })

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["risk_level"], "High")
        self.assertIn("ai_explanation", result)

    def test_detection_analysis(self):

        analysis_result = {
            "alerts": [
                {
                    "alert_id": "DET-001-test",
                    "rule_id": "DET-001",
                    "rule_name": "SSH Brute Force",
                    "description": "Multiple failed SSH logins.",
                    "severity": "high",
                    "source_ip": "192.0.2.10",
                    "evidence": ["Sample test evidence"]
                }
            ],
            "risk_assessment": {
                "score": 85,
                "level": "critical",
                "explanation": "Risk based on detected alerts."
            },
            "mitre_candidates": [
                {
                    "technique_id": "T1110",
                    "technique_name": "Brute Force"
                }
            ],
            "recommendations": [
                "Review SSH authentication logs."
            ],
            "escalation": {
                "action": "urgent_analyst_review",
                "priority": "critical",
                "simulated": True
            }
        }

        result = self.rag.analyze_detection_results(
            analysis_result
        )

        self.assertEqual(result["status"], "success")

        # Original risk score must remain unchanged.
        self.assertEqual(result["risk_score"], 85)
        self.assertEqual(result["risk_level"], "critical")

        # Original detection information must be preserved.
        self.assertEqual(
            result["alerts"],
            analysis_result["alerts"]
        )

        self.assertEqual(
            result["mitre_candidates"],
            analysis_result["mitre_candidates"]
        )

        self.assertEqual(
            result["recommendations"],
            analysis_result["recommendations"]
        )

        self.assertEqual(
            result["escalation"],
            analysis_result["escalation"]
        )

    def test_invalid_threat_input(self):

        result = self.rag.analyze_threat({})

        self.assertEqual(result["status"], "error")

    def test_invalid_detection_input(self):

        result = self.rag.analyze_detection_results(None)

        self.assertEqual(result["status"], "error")

    def test_empty_question(self):

        result = self.rag.ask_question("")

        self.assertEqual(result["status"], "error")

    def test_answer_question_compatibility(self):

        result = self.rag.answer_question(
            "How can SSH login attacks be prevented?"
        )

        self.assertEqual(result["status"], "success")
        self.assertIn("answer", result)

    def test_groq_fallback_without_api_key(self):

        self.rag.client = None

        result = self.rag._call_groq(
            "Test prompt",
            fallback="Fallback test response"
        )

        self.assertIn("Fallback Mode - No API Key", result)
        self.assertIn("Fallback test response", result)

    def test_groq_fallback_when_api_fails(self):

        self.rag.client = object()

        with patch.object(
            self.rag,
            "_call_groq",
            wraps=self.rag._call_groq
        ):
            # Simulate unavailable client through a mock.
            class BrokenClient:
                class chat:
                    class completions:
                        @staticmethod
                        def create(**kwargs):
                            raise RuntimeError("API unavailable")

            self.rag.client = BrokenClient()

            result = self.rag._call_groq(
                "Test prompt",
                fallback="Safe fallback response"
            )

        self.assertIn("Fallback Mode - API Unavailable", result)
        self.assertIn("Safe fallback response", result)


if __name__ == "__main__":
    unittest.main()
