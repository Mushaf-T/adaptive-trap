# 14. Demo Guide

## 14.1 Introduction

This document provides a step-by-step guide for demonstrating the Adaptive Trap prototype.

The demonstration is intended to explain the project architecture, available functionality, and expected analysis workflow.

Only features that are implemented and verified should be presented as working features.

## 14.2 Demo Objectives

The demonstration aims to:

- Introduce the Adaptive Trap project.
- Explain the problem it addresses.
- Present the system architecture.
- Explain the security analysis workflow.
- Demonstrate available backend functionality.
- Present the frontend dashboard, if integrated.
- Explain detection, risk assessment, and advisory components.
- Discuss limitations and future improvements.

## 14.3 Demo Preparation

Before starting the demonstration:

1. Ensure the required development environment is available.
2. Verify the backend configuration.
3. Check database availability if persistence is being demonstrated.
4. Prepare safe sample security logs.
5. Confirm required dependencies are installed.
6. Verify the available frontend and backend components.
7. Ensure no credentials or sensitive information are visible.

## 14.4 Project Introduction

Start by introducing Adaptive Trap as a resource-aware adaptive hybrid honeypot project.

Explain that its purpose is to support defensive security monitoring by analysing suspicious activity and evaluating whether further controlled investigation is appropriate.

## 14.5 Architecture Explanation

Present the system architecture and explain its major components:

- Input and log collection
- Event normalization
- Session reconstruction
- Behavioural feature extraction
- Detection and classification
- Risk assessment
- MITRE ATT&CK mapping
- Escalation policy
- RAG-based explanation
- Backend API
- Database
- Frontend dashboard

Explain that machine learning predictions, risk scores, and escalation decisions are separate outputs.

## 14.6 Backend Demonstration

If the backend is running:

1. Start the FastAPI application using the configured development command.
2. Open the health endpoint.
3. Show the API response.
4. Open the ML status endpoint.
5. Explain whether a valid model artifact is available.

Example local endpoints:

- `http://localhost:8000/health`
- `http://localhost:8000/api/v1/ml/status`

Only demonstrate endpoints that have been verified to work.

## 14.7 Security Analysis Demonstration

If the relevant analysis modules are integrated:

1. Provide a safe sample log.
2. Show input validation.
3. Explain how events are normalized.
4. Present reconstructed sessions.
5. Explain extracted behavioural features.
6. Show detection results.
7. Present the risk assessment.
8. Explain relevant MITRE ATT&CK mapping candidates.
9. Show the escalation policy outcome.

Use synthetic or approved sample data for the demonstration.

## 14.8 RAG Demonstration

If the RAG module is working:

1. Provide a sample threat analysis result.
2. Show the retrieved knowledge-base context.
3. Present the generated or fallback explanation.
4. Ask a general defensive cybersecurity question.
5. Explain that RAG provides advisory information only.

RAG must not independently modify risk scores or authorize escalation.

## 14.9 Dashboard Demonstration

If the frontend is integrated:

- Open the dashboard.
- Present available system information.
- Show security events and detection alerts.
- Explain risk assessment information.
- Present available visualizations.
- Show escalation policy decisions.
- Explain advisory threat information.

Do not present planned dashboard features as completed functionality.

## 14.10 Safety Considerations

During the demonstration:

- Use authorized sample data.
- Do not expose real credentials or private information.
- Do not execute untrusted commands.
- Do not connect high-interaction honeypots to public networks.
- Keep escalation decisions simulated unless an approved isolated lab setup is available.
- Avoid presenting simulated activity as real attacker activity.

## 14.11 Limitations to Explain

The demonstration should clearly communicate:

- The current prototype development status.
- Whether the ML model is available and validated.
- Whether the modules are fully integrated.
- Whether data comes from samples or live telemetry.
- Whether escalation is simulated.
- Any known limitations of the RAG knowledge base.

## 14.12 Conclusion

Conclude the demonstration by summarizing how Adaptive Trap combines honeypot concepts, behavioural analysis, machine learning inference, risk assessment, and contextual security explanations.

Emphasize the project's focus on explainability, resource awareness, and controlled defensive cybersecurity experimentation.
