# 4. Product Requirements Document (PRD)

## 4.1 Document Purpose

This Product Requirements Document defines the functional expectations, major capabilities, users, and operational requirements of Adaptive Trap.

It provides a common reference for the development team to understand what the system is expected to deliver.

## 4.2 Product Overview

Adaptive Trap is a resource-aware cybersecurity platform designed to analyze suspicious activities through a hybrid honeypot approach.

The platform combines security telemetry processing, behavioural detection, machine learning, explainable risk assessment, threat intelligence mapping, selective escalation policies, and knowledge-based explanations.

A centralized web dashboard provides access to analysis results and security information.

## 4.3 Target Users

The intended users include:

### Security Administrators
- Monitor suspicious activities.
- Review alerts and risk assessments.
- Understand the evidence behind detected threats.
- Review escalation decisions.

### Security Analysts
- Examine collected events and reconstructed sessions.
- Analyze behavioural patterns.
- Review candidate threat intelligence mappings.
- Use knowledge-based explanations to understand security events.

### Project Demonstrators
- Upload or use controlled sample telemetry.
- Demonstrate the system's analysis workflow.
- Review dashboard functionality and generated results.

## 4.4 Product Goals

The product aims to:

1. Centralize security event analysis.
2. Improve visibility into suspicious activities.
3. Correlate related events into meaningful sessions.
4. Support rule-based and machine learning-based detection.
5. Provide explainable risk assessments.
6. Support evidence-based threat intelligence mapping.
7. Evaluate escalation eligibility through configurable policies.
8. Provide understandable cybersecurity explanations.
9. Present results through an accessible dashboard.
10. Maintain safe and controlled operation.

## 4.5 Functional Requirements

| ID | Requirement | Description |
|---|---|---|
| FR-01 | Health Monitoring | The backend shall provide a health endpoint. |
| FR-02 | Log Input | The system shall accept supported telemetry inputs. |
| FR-03 | Input Validation | The system shall validate supported file formats and records. |
| FR-04 | Event Normalization | The system shall convert input records into a shared event structure. |
| FR-05 | Session Reconstruction | The system shall group related events using documented correlation rules. |
| FR-06 | Rule-Based Detection | The system shall identify defined suspicious behavioural patterns. |
| FR-07 | Feature Extraction | The system shall prepare documented behavioural features. |
| FR-08 | ML Classification | The system shall support Random Forest inference when a valid model artifact is available. |
| FR-09 | Risk Assessment | The system shall calculate explainable risk scores between 0 and 100. |
| FR-10 | Threat Mapping | The system shall provide candidate MITRE ATT&CK mappings when supported by evidence. |
| FR-11 | Escalation Policy | The system shall evaluate escalation eligibility according to configured policies. |
| FR-12 | RAG Explanation | The system shall retrieve relevant cybersecurity knowledge for explanations. |
| FR-13 | Security Q&A | The system shall support cybersecurity questions through the knowledge-based module. |
| FR-14 | Dashboard | The frontend shall display available security analysis results. |
| FR-15 | Testing | Core components shall have documented tests and results. |

## 4.6 Non-Functional Requirements

### Performance
- The system should process supported sample telemetry within reasonable time.
- External AI requests should use configured timeouts.
- The system should avoid unnecessary resource consumption.

### Security
- The system must operate within an authorized and controlled environment.
- API keys and credentials must not be exposed in source code.
- Uploaded log content must be treated as data, not executable instructions.
- High-interaction experiments must remain isolated.

### Reliability
- The system should handle invalid input gracefully.
- The backend should provide meaningful error responses.
- The RAG module should support fallback responses when the external AI service is unavailable.

### Maintainability
- The system should follow a modular architecture.
- Shared data contracts should be documented.
- Changes to interfaces should be coordinated across modules.

### Usability
- The dashboard should present information clearly.
- Risk assessments should include understandable explanations.
- Sample or simulated results should be clearly identified.

### Scalability
- The architecture should allow additional telemetry sources and detection capabilities to be introduced in future development.

## 4.7 Major Product Modules

| Module | Responsibility |
|---|---|
| Telemetry Collection | Receives security-related events. |
| Event Processing | Validates and normalizes telemetry. |
| Session Management | Groups related events into sessions. |
| Detection Engine | Identifies suspicious patterns. |
| Feature and ML Module | Extracts features and supports classification. |
| Risk Engine | Calculates explainable risk scores. |
| Threat Intelligence | Provides candidate MITRE ATT&CK mappings. |
| Escalation Policy | Evaluates escalation eligibility. |
| RAG Module | Retrieves knowledge and generates explanations. |
| Dashboard | Presents security information. |

## 4.8 Data and Output Requirements

The system is expected to work with structured information such as:

- Event identifiers.
- Timestamps.
- Event sources and types.
- Source IP information where available.
- Session identifiers.
- Usernames and request metadata where available.
- Detection alerts and evidence references.
- Model predictions and model status.
- Risk scores and explanations.
- Escalation decisions.
- Retrieved cybersecurity reference information.

Missing or unavailable fields should be represented clearly rather than treated as verified information.

## 4.9 Constraints

The product is subject to the following constraints:

- The initial prototype uses controlled sample or imported telemetry.
- Machine learning inference depends on a compatible and trusted model artifact.
- Groq functionality depends on API availability and valid credentials.
- Knowledge-based explanations depend on the available reference material.
- Escalation decisions remain simulated in the initial prototype.
- Production deployment and unrestricted high-interaction behaviour are outside the prototype scope.

## 4.10 Acceptance Criteria

The product will be considered to have met its prototype requirements when:

1. The backend health endpoint responds correctly.
2. Supported sample telemetry can be submitted and validated.
3. Event normalization follows the shared contract.
4. Related events can be grouped according to documented rules.
5. Defined suspicious patterns can produce detection results.
6. Model availability and prediction status are reported accurately.
7. Risk assessments include scores and explanations.
8. Threat mappings include supporting evidence.
9. Escalation decisions are clearly identified as simulated.
10. The RAG module can retrieve relevant knowledge-base information.
11. The dashboard displays available analysis results.
12. Core functionality has documented testing evidence.

## 4.11 Future Enhancements

Potential future improvements include:

- Expanding the cybersecurity knowledge base.
- Improving retrieval with multiple relevant documents.
- Adding more telemetry sources.
- Improving behavioural feature extraction.
- Evaluating machine learning models using larger labelled datasets.
- Adding richer session timelines and reporting.
- Integrating isolated high-interaction honeypot environments after appropriate safety validation.

---

**Document Status:** Initial product requirements baseline. Requirements may be refined as implementation and testing progress.
