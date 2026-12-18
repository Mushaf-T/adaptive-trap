import json
from rag_engine import RAGEngine

rag = RAGEngine()

# Test 1: Fake R3 output
sample_r3_output = {
    "threat_type": "SSH Brute Force",
    "risk_score": 85,
    "risk_level": "High"
}
print("--- Test 1: Threat Analysis ---")
print(json.dumps(rag.analyze_threat(sample_r3_output), indent=2))

# Test 2: User question
print("\n--- Test 2: Security Question ---")
print(json.dumps(rag.ask_question("How do I stop attackers from guessing my web login?"), indent=2))