# 9. Data Flow

## 9.1 Introduction

This document explains how data moves through the Adaptive Trap system, from security log input to analysis results and dashboard presentation.

The data flow follows a structured pipeline to ensure that events are processed, analyzed, and presented in an understandable format.

## 9.2 Overall Data Flow

The system follows these major stages:

1. Security log input
2. Input validation
3. Event normalization
4. Session reconstruction
5. Behavioural feature extraction
6. Detection and classification
7. Risk assessment
8. MITRE ATT&CK mapping
9. Escalation policy evaluation
10. RAG-based explanation
11. Backend response and data storage
12. Dashboard presentation

## 9.3 Data Flow Diagram

```text
       Security Logs / Sample Telemetry
                    |
                    v
             Input Validation
                    |
                    v
            Event Normalization
                    |
                    v
           Session Reconstruction
                    |
                    v
       Behavioural Feature Extraction
                    |
                    v
          +---------+---------+
          |                   |
          v                   v
    Detection Rules      ML Classifier
          |                   |
          +---------+---------+
                    |
                    v
             Risk Assessment
                    |
                    v
           MITRE ATT&CK Mapping
                    |
                    v
           Escalation Evaluation
                    |
          +---------+---------+
          |                   |
          v                   v
    RAG Knowledge Base   Policy Result
          |                   |
          v                   |
    Threat Explanation        |
          |                   |
          +---------+---------+
                    |
                    v
              FastAPI Backend
                    |
             +------+------+
             |             |
             v             v
          Database     Dashboard
```

## 9.4 Input Data

The system is designed to work with security telemetry from the following sources:

- SSH activity logs
- HTTP activity logs
- FTP activity logs
- Sample or imported security log records

Only supported and validated input formats should be processed.

## 9.5 Event Normalization

After validation, input records are converted into a common event structure.

This helps different log sources follow a consistent format.

Normalized event information may include:

- Event source
- Timestamp
- Source IP address, when available
- Event type
- Relevant activity details

## 9.6 Session Reconstruction

Related events are grouped into activity sessions using documented reconstruction rules and available identifiers.

This stage helps the system analyze sequences of activity instead of treating every event independently.

## 9.7 Feature Extraction

The system extracts behavioural indicators from reconstructed sessions.

Examples include:

- Failed SSH login count
- Successful SSH login count
- HTTP 404 count
- HTTP login failure count
- FTP login failure count
- Sensitive path count
- Suspicious command indicator count

The extracted features are prepared according to the defined feature schema.

## 9.8 Detection and Classification

The extracted features are passed to the detection and classification components.

The detection engine applies deterministic rules to identify suspicious patterns.

The Random Forest component provides an ML prediction only when a valid model artifact is available.

Detection alerts and ML predictions are maintained as separate outputs.

## 9.9 Risk Assessment

The risk assessment component evaluates relevant activity indicators and produces an explainable score between 0 and 100.

The score is separate from the ML prediction.

The assessment should include the reasons supporting the assigned risk level.

## 9.10 MITRE ATT&CK Mapping

Detected behaviour is reviewed for possible mapping to relevant MITRE ATT&CK techniques.

Mappings should only be included when sufficient evidence is available.

## 9.11 Escalation Evaluation

The escalation policy evaluates whether activity meets predefined conditions.

In the prototype, escalation decisions are treated as simulated policy outcomes unless an approved isolated lab workflow is implemented.

The policy does not automatically authorize real-world actions.

## 9.12 RAG-Based Explanation

The RAG module retrieves relevant information from the cybersecurity knowledge base.

It provides contextual explanations and defensive recommendations.

If Groq is configured, it may be used to generate an explanation. Otherwise, the module can use its fallback response.

RAG does not independently modify risk scores or escalation decisions.

## 9.13 Output and Presentation

The processed results are returned through the backend API.

Depending on the implemented integration, relevant records may be stored in PostgreSQL and displayed through the React dashboard.

Dashboard information may include:

- Security events
- Detection alerts
- ML availability and predictions
- Risk assessments
- MITRE ATT&CK mapping candidates
- Escalation policy decisions
- Threat explanations

## 9.14 Data Flow Limitations

The complete pipeline represents the intended system workflow.

Not every stage should be considered fully integrated or runtime-verified until implementation and testing confirm it.

The prototype must clearly distinguish sample data, imported logs, and actual honeypot telemetry.

## 9.15 Summary

The Adaptive Trap data flow provides a structured approach to processing security telemetry. Each stage contributes to behavioural analysis and explainable threat assessment while keeping machine learning, risk scoring, advisory explanations, and escalation decisions separate.
