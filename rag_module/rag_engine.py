import os
import json
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# .env file se API key aur model load karna
load_dotenv()

DEFAULT_KB_PATH = Path(__file__).resolve().parent / "knowledge_base.json"
DEFAULT_GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")

class RAGEngine:
    def __init__(self, kb_path=None):
        resolved_path = Path(kb_path) if kb_path else DEFAULT_KB_PATH
        with open(resolved_path, "r", encoding="utf-8") as f:
            self.kb = json.load(f)

        # TF-IDF search ke liye text tayar karna
        self.corpus = [item["topic"] + " " + item["info"] for item in self.kb]
        self.vectorizer = TfidfVectorizer()
        self.tfidf_matrix = self.vectorizer.fit_transform(self.corpus)

        # Groq client setup
        self.api_key = os.getenv("GROQ_API_KEY")
        self.model = os.getenv("GROQ_MODEL", DEFAULT_GROQ_MODEL)
        self.client = Groq(api_key=self.api_key, timeout=15.0) if self.api_key else None

    def retrieve_context(self, query):
        """TF-IDF use karke sab se relevant cybersecurity info dhoondhna"""
        if not query:
            return ""
        query_vec = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vec, self.tfidf_matrix).flatten()
        best_idx = scores.argmax()
        if scores[best_idx] > 0.05:
            return self.kb[best_idx]["info"]
        return "General cybersecurity best practices apply."

    def analyze_threat(self, threat_data):
        """R3 ke detection result ko simple language mein explain karna"""
        if not threat_data or "threat_type" not in threat_data:
            return {
                "status": "error",
                "message": "Invalid input: threat_type is required."
            }

        threat_type = threat_data.get("threat_type", "Unknown Threat")
        risk_level = threat_data.get("risk_level", "Medium")
        context = self.retrieve_context(threat_type)

        prompt = (
            f"Explain this cybersecurity alert in 3 simple sentences for a student/admin:\n"
            f"Threat: {threat_type}\n"
            f"Risk Level: {risk_level}\n"
            f"Reference Info: {context}\n"
            f"Provide a clear explanation and one immediate action to take."
        )

        ai_explanation = self._call_groq(prompt, fallback=context)

        return {
            "status": "success",
            "threat_type": threat_type,
            "retrieved_context": context,
            "ai_explanation": ai_explanation
        }

    def ask_question(self, user_question):
        """User ke security question ka answer dena"""
        if not user_question or not user_question.strip():
            return {"status": "error", "message": "Question cannot be empty."}

        context = self.retrieve_context(user_question)
        prompt = (
            f"Answer this cybersecurity question simply using the reference info:\n"
            f"Question: {user_question}\n"
            f"Reference Info: {context}"
        )
        answer = self._call_groq(prompt, fallback=f"Based on our knowledge base: {context}")

        return {
            "status": "success",
            "question": user_question,
            "retrieved_context": context,
            "answer": answer
        }

    def _call_groq(self, prompt, fallback):
        """Safe API call with timeout and fallback agar API fail ho jaye"""
        if not self.client:
            return f"[Fallback Mode - No API Key] {fallback}"
        try:
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                max_tokens=500,
                timeout=15.0
            )
            return response.choices[0].message.content
        except Exception:
            return f"[Fallback Mode - API Unavailable] {fallback}"