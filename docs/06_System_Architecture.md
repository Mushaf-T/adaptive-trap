# 6. System Architecture

## 6.1 Introduction

This document describes the proposed system architecture of Adaptive Trap. It explains the major components, their responsibilities, communication flow, and selected technologies.

Adaptive Trap follows a modular architecture in which telemetry processing, detection, machine learning, risk assessment, threat intelligence, knowledge retrieval, and frontend visualization are handled by separate components.

The architecture is designed to support gradual development, maintainability, and controlled integration between modules.

## 6.2 Architectural Overview

The system is organized into the following major layers:

1. Telemetry and Data Input Layer
2. Backend Processing Layer
3. Detection and Analysis Layer
4. Intelligence and Explanation Layer
5. Data Storage Layer
6. Frontend Presentation Layer

## 6.3 High-Level Architecture
                    ADAPTIVE TRAP
                          |
              Security Telemetry / Logs
                          |
                   Input Validation
                          |
                  Event Normalization
                          |
                 Session Reconstruction
                          |
              Behavioural Feature Extraction
                          |
             +------------+------------+
             |                         |
       Detection Engine          ML Classifier
             |                         |
             +------------+------------+
                          |
                   Risk Assessment
                          |
                 MITRE ATT&CK Mapping
                          |
                  Escalation Policy
                          |
                 FastAPI Backend
                    /        \
                   /          \
             PostgreSQL    React Dashboard
                   |
             RAG Explanation
             (Advisory Only)




## 6.4 Telemetry and Data Input Layer

This layer receives security-related information from supported sources.

Planned telemetry sources include:

- SSH and Telnet honeypot logs.
- HTTP service logs.
- FTP service logs.
- Controlled sample and imported log files.

For the initial prototype, controlled sample or imported telemetry is used to demonstrate the analysis workflow.

## 6.5 Backend Processing Layer

The backend is developed using Python and FastAPI.

Its responsibilities include:

- Receiving requests from the frontend.
- Validating input data.
- Coordinating processing modules.
- Providing API endpoints.
- Returning structured responses.
- Managing communication with persistent storage.

The shared API and data contracts help maintain consistency between different modules.

## 6.6 Event Processing and Session Reconstruction

The event-processing component converts supported log records into a common normalized event structure.

A normalized event may contain:

- Event ID.
- Timestamp.
- Source.
- Event type.
- Source IP.
- Session ID.
- Username.
- Request method or path.
- Additional attributes.

Session reconstruction groups related events according to documented correlation rules.

## 6.7 Detection and Machine Learning Layer

This layer analyzes reconstructed activity to identify suspicious behaviour.

It includes two distinct analysis approaches.

### Rule-Based Detection

Predefined rules identify suspicious patterns and generate alerts with supporting evidence.

### Machine Learning Classification

A Random Forest classifier is planned to classify behavioural features.

The classifier reports its prediction and model status separately from the risk assessment.

A missing or unvalidated model must not be represented as a successfully validated classifier.

## 6.8 Risk Assessment Layer

The risk engine calculates a score between 0 and 100.

It considers documented indicators, evidence, and scoring criteria to explain the assigned risk level.

The machine learning prediction and risk score are separate outputs. A model prediction alone does not determine escalation eligibility.

## 6.9 Threat Intelligence Layer

This component supports candidate mapping of suspicious behaviour to MITRE ATT&CK techniques.

Each proposed mapping should include:

- Technique identifier.
- Technique name.
- Supporting evidence.
- Mapping rationale.

Mappings without sufficient evidence should not be treated as confirmed.

## 6.10 Escalation Policy Layer

The escalation component evaluates whether additional interaction is eligible under configured policies.

For the initial prototype:

- Decisions are simulated.
- Eligibility is displayed with a reason.
- Policy versions and evidence references can be recorded.
- No uncontrolled high-interaction activity is performed.

The broader project vision includes a separate isolated laboratory environment for approved high-interaction experiments.

## 6.11 RAG and Knowledge Explanation Layer

The RAG component provides contextual cybersecurity explanations.

Its current shared implementation uses:

- JSON-based cybersecurity knowledge base.
- TF-IDF vectorization.
- Cosine similarity for retrieval.
- Optional Groq API integration.
- Fallback responses when the external API is unavailable.

The RAG component assists users in understanding security information. It does not independently determine risk scores or authorize escalation.

## 6.12 Data Storage Layer

PostgreSQL is the selected database technology for persistent storage.

The planned storage responsibilities include:

- Normalized security events.
- Reconstructed sessions.
- Detection alerts.
- Behavioural analysis results.
- Risk assessments.
- Threat intelligence mappings.
- Escalation decisions.
- Relevant audit information.

Database integration and persistence must be verified during implementation.

## 6.13 Frontend Presentation Layer

The frontend uses React and TypeScript.

Its responsibilities include presenting available system information through a centralized dashboard.

Planned dashboard areas include:

- Overview.
- Attack Sessions.
- Risk Analysis.
- Threat Intelligence.
- Evaluation.

The dashboard is intended to help users understand security events and review analysis results.

## 6.14 Technology Stack

| Layer | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React, TypeScript |
| Database | PostgreSQL |
| Data Processing | pandas |
| Machine Learning | scikit-learn |
| Model | Random Forest |
| Retrieval | TF-IDF |
| AI Explanation | Groq API |
| Visualization | Chart.js, React Flow where useful |
| Testing | pytest |
| Containerization | Docker |
| Version Control | Git, GitHub |

## 6.15 Security Architecture Principles

The system follows these security principles:

- Operate only in authorized and controlled environments.
- Keep high-interaction services isolated.
- Restrict unnecessary network connectivity.
- Validate all incoming telemetry.
- Treat uploaded log contents as untrusted data.
- Store secrets outside source code.
- Maintain separation between detection, risk assessment, and escalation.
- Clearly identify simulated operations.

## 6.16 Architecture Limitations

The initial prototype does not represent the complete production architecture.

Some components may remain under development or may be demonstrated using controlled sample data.

Actual honeypot deployment, persistent database integration, machine learning evaluation, and dashboard integration must be confirmed through implementation and testing evidence.

## 6.17 Conclusion

The proposed architecture provides a modular foundation for Adaptive Trap. It separates data collection, processing, detection, risk assessment, threat intelligence, escalation, knowledge retrieval, and visualization.

This separation supports independent module development and controlled integration while preserving the overall project vision.
