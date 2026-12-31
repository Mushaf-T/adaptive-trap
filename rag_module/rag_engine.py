
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


load_dotenv()

DEFAULT_KB_PATH = Path(__file__).resolve().parent / "knowledge_base.json"
DEFAULT_GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")


class RAGEngine:

    def __init__(self, kb_path=None):

        resolved_path = Path(kb_path) if kb_path else DEFAULT_KB_PATH

        with open(resolved_path, "r", encoding="utf-8") as file:
            self.kb = json.load(file)

        if not isinstance(self.kb, list) or not self.kb:
            raise ValueError("Knowledge base must contain at least one entry.")

        self.corpus = [
            f"{item['topic']} {item['info']}"
            for item in self.kb
        ]

        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = self.vectorizer.fit_transform(self.corpus)

        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv("GROQ_MODEL", DEFAULT_GROQ_MODEL)

        self.client = (
            Groq(api_key=self.api_key, timeout=15.0)
            if self.api_key else None
        )

    def retrieve_context(self, query, top_k=3):

        if not query or not query.strip():
            return ""

        query_vector = self.vectorizer.transform([query])

        scores = cosine_similarity(
            query_vector,
            self.tfidf_matrix
        ).flatten()

        ranked_indices = scores.argsort()[::-1]

        results = []

        for index in ranked_indices[:top_k]:

            if scores[index] <= 0.05:
                continue

            item = self.kb[index]

            results.append(
                f"Topic: {item['topic']}\n"
                f"Information: {item['info']}"
            )

        if not results:
            return "No directly matching knowledge-base entry found."

        return "\n\n".join(results)

    def analyze_threat(self, threat_data):

        if not isinstance(threat_data, dict):
            return {
                "status": "error",
                "message": "Threat data must be a dictionary."
            }

        if not threat_data.get("threat_type"):
            return {
                "status": "error",
                "message": "threat_type is required."
            }

        threat_type = threat_data["threat_type"]
        risk_level = threat_data.get("risk_level", "Unknown")

        context = self.retrieve_context(threat_type)

        prompt = f"""
Explain this detected cybersecurity alert in simple language.

Threat type: {threat_type}
Risk level: {risk_level}

Retrieved knowledge:
{context}

Rules:
- Use only the supplied detection facts.
- Do not invent evidence, events, or attack details.
- Explain the threat and provide defensive advice.
- Do not change the supplied risk level.
"""

        explanation = self._call_groq(
            prompt,
            fallback=context
        )

        return {
            "status": "success",
            "threat_type": threat_type,
            "risk_level": risk_level,
            "retrieved_context": context,
            "ai_explanation": explanation
        }

    def analyze_detection_results(self, analysis_result):

        if not isinstance(analysis_result, dict):
            return {
                "status": "error",
                "message": "Analysis result must be a dictionary."
            }

        alerts = analysis_result.get("alerts", [])
        risk = analysis_result.get("risk_assessment", {})
        mitre = analysis_result.get("mitre_candidates", [])
        recommendations = analysis_result.get("recommendations", [])
        escalation = analysis_result.get("escalation", {})

        if not isinstance(alerts, list):
            return {
                "status": "error",
                "message": "Invalid alerts data."
            }

        if not isinstance(risk, dict):
            return {
                "status": "error",
                "message": "Invalid risk assessment."
            }

        # Convert actual detection results into searchable text.
        alert_text = []

        for alert in alerts:

            if not isinstance(alert, dict):
                continue

            alert_text.append(
                f"{alert.get('rule_name', '')} "
                f"{alert.get('description', '')} "
                f"{alert.get('severity', '')}"
            )

        query = " ".join(alert_text)

        context = self.retrieve_context(query) if query else (
            "No detected alerts available."
        )

        # Preserve the original Member 5 risk assessment.
        original_score = risk.get("score")
        original_level = risk.get("level")

        detection_facts = {
            "alerts": alerts,
            "risk_assessment": risk,
            "mitre_candidates": mitre,
            "recommendations": recommendations,
            "escalation": escalation
        }

        prompt = f"""
You are a defensive cybersecurity report assistant.

Prepare a readable security analysis explanation using the
actual analysis results and retrieved knowledge below.

ACTUAL ANALYSIS RESULTS:
{json.dumps(detection_facts, indent=2, default=str)}

RETRIEVED KNOWLEDGE:
{context}

STRICT RULES:
1. Never invent alerts, evidence, IP addresses, or detection results.
2. Never calculate or modify the risk score.
3. Never change the risk level.
4. Never invent MITRE ATT&CK mappings.
5. Preserve existing recommendations and escalation decisions.
6. Clearly distinguish detected facts from general advice.
7. Provide defensive recommendations only.
8. If information is unavailable, state that it is unavailable.

Write a short report with:
- Threat summary
- Explanation of detected alerts
- Risk assessment explanation
- Defensive recommendations
"""

        explanation = self._call_groq(
            prompt,
            fallback=(
                "AI explanation unavailable. "
                "Use the original detection results and retrieved "
                "knowledge-base information for manual review.\n\n"
                + context
            )
        )

        return {
            "status": "success",
            "risk_score": original_score,
            "risk_level": original_level,
            "alerts": alerts,
            "mitre_candidates": mitre,
            "recommendations": recommendations,
            "escalation": escalation,
            "retrieved_context": context,
            "ai_report": explanation
        }

    def ask_question(self, user_question):

        if not user_question or not user_question.strip():
            return {
                "status": "error",
                "message": "Question cannot be empty."
            }

        context = self.retrieve_context(user_question)

        prompt = f"""
Answer this defensive cybersecurity question simply.

Question:
{user_question}

Reference knowledge:
{context}

Use the reference knowledge. Do not invent facts.
If the reference is insufficient, say so.
"""

        answer = self._call_groq(
            prompt,
            fallback=f"Knowledge-base information:\n{context}"
        )

        return {
            "status": "success",
            "question": user_question,
            "retrieved_context": context,
            "answer": answer
        }

    # Compatibility with the existing R2 adapter.
    def answer_question(self, question):
        return self.ask_question(question)

    def _call_groq(self, prompt, fallback):

        if not self.client:
            return f"[Fallback Mode - No API Key]\n{fallback}"

        try:

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                max_tokens=700,
                timeout=15.0
            )

            content = response.choices[0].message.content

            return content or fallback

        except Exception:
            return (
                "[Fallback Mode - API Unavailable]\n"
                + fallback
            )
