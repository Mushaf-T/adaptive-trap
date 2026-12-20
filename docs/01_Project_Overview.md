# 1. Project Overview

## 1.1 Project Title

**Adaptive Trap – A Resource-Aware Adaptive Hybrid Honeypot for Behaviour-Based Threat Detection and Selective Interaction Escalation**

## 1.2 Introduction

Adaptive Trap is a defensive cybersecurity project designed to monitor, analyze, and understand suspicious activities within a controlled environment. It uses a hybrid honeypot approach combined with behaviour-based threat detection to identify potentially malicious interactions.

The system aims to collect security events from different services, process the collected data, identify suspicious behaviour, and present meaningful security insights through a centralized dashboard.

Unlike traditional monitoring approaches that primarily rely on predefined rules, Adaptive Trap combines rule-based detection, machine learning, risk assessment, and knowledge-based explanations to support more informed security analysis.

## 1.3 Project Background

Cybersecurity threats continue to affect servers, web applications, and network services. Common suspicious activities include repeated login failures, unauthorized access attempts, directory enumeration, and reconnaissance.

Traditional security monitoring systems may generate large amounts of alerts without providing sufficient behavioural context.

Adaptive Trap addresses this challenge by proposing a system that reconstructs activities into sessions, extracts behavioural features, evaluates suspicious patterns, and assigns explainable risk scores.

## 1.4 Problem Statement

Security monitoring systems often face challenges in identifying suspicious behaviour, correlating related events, prioritizing threats, and presenting understandable security information.

A lack of contextual analysis can make it difficult for administrators to distinguish ordinary activity from potentially malicious behaviour.

Therefore, a resource-aware system is needed to collect security telemetry, analyze behavioural patterns, assess risk, and provide understandable explanations while maintaining a controlled and isolated environment.

## 1.5 Proposed Solution

Adaptive Trap proposes an adaptive hybrid honeypot platform that combines multiple cybersecurity techniques.

The proposed solution includes:

- Collection and normalization of security events.
- Reconstruction of related events into sessions.
- Behavioural feature extraction.
- Rule-based suspicious activity detection.
- Machine learning-based behaviour classification.
- Explainable risk scoring.
- Evidence-based MITRE ATT&CK technique mapping.
- Policy-based selective interaction escalation.
- Knowledge-based threat explanations.
- A centralized web dashboard for monitoring and analysis.

For the initial prototype, analysis focuses on safe sample or imported telemetry. Escalation decisions are simulated rather than performing uncontrolled interactions with suspicious systems.

## 1.6 Project Objectives

The main objectives are:

1. Develop a centralized platform for cybersecurity event analysis.
2. Support the normalization of security logs into a shared event structure.
3. Reconstruct related events into meaningful sessions.
4. Extract behavioural features from collected telemetry.
5. Implement rule-based detection for suspicious activities.
6. Establish a Random Forest classification baseline.
7. Calculate explainable risk scores between 0 and 100.
8. Associate suspicious activities with relevant MITRE ATT&CK techniques where evidence supports the mapping.
9. Introduce a policy-based escalation mechanism.
10. Provide a dashboard for security monitoring and analysis.
11. Integrate knowledge-based threat explanations through a RAG component.

## 1.7 Technology Overview

The selected project technology stack includes:

| Component | Technology |
|---|---|
| Backend API | Python, FastAPI |
| Frontend | React, TypeScript |
| Database | PostgreSQL |
| Data Processing | pandas |
| Machine Learning | scikit-learn |
| Classification Model | Random Forest |
| Knowledge Retrieval | TF-IDF |
| AI Integration | Groq API (optional) |
| Data Visualization | Chart.js |
| Testing | pytest |
| Containerization | Docker |
| Version Control | Git and GitHub |

## 1.8 Project Architecture Overview

The proposed system follows a modular architecture consisting of:

1. **Telemetry Collection:** Receives security events from supported sources.
2. **Event Processing:** Validates and normalizes collected records.
3. **Session Reconstruction:** Groups related events into sessions.
4. **Detection and Feature Extraction:** Identifies suspicious patterns and prepares behavioural features.
5. **Machine Learning:** Classifies behaviour using a Random Forest baseline.
6. **Risk Assessment:** Calculates explainable risk scores.
7. **Threat Intelligence:** Supports evidence-based MITRE ATT&CK mapping.
8. **Escalation Policy:** Evaluates whether interaction escalation is eligible.
9. **RAG Module:** Retrieves relevant cybersecurity knowledge and generates explanations.
10. **Dashboard:** Displays events, alerts, risk information, and analysis results.

## 1.9 Project Scope

The project is being developed in stages.

The initial prototype focuses on safe telemetry analysis, core backend services, detection, risk assessment, knowledge-based explanations, and dashboard functionality.

The broader project vision includes low-interaction honeypot services and a separately isolated high-interaction laboratory environment.

Actual high-interaction deployment, unrestricted command execution, automatic firewall blocking, and uncontrolled outbound connections are outside the initial prototype scope.

## 1.10 Expected Outcome

The expected outcome is a modular cybersecurity analysis platform that can process security telemetry, identify suspicious behavioural patterns, provide explainable risk assessments, and present results through a centralized dashboard.

The prototype will demonstrate the core analysis workflow using controlled sample data and simulated escalation decisions.
