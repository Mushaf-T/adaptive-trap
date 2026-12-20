# 5. Functional and Non-Functional Requirements

## 5.1 Introduction

This document defines the functional and non-functional requirements of Adaptive Trap. These requirements describe the services the system is expected to provide and the quality standards it should maintain.

## 5.2 Functional Requirements

Functional requirements describe the specific operations and capabilities of the system.

### FR-01: Backend Health Monitoring
The system shall provide a health endpoint to indicate whether the backend API is running.

### FR-02: Telemetry Input
The system shall support the submission of security telemetry in supported formats, including CSV, JSON, and TXT where corresponding parsers are available.

### FR-03: Input Validation
The system shall validate incoming files and records before processing them.

### FR-04: Event Normalization
The system shall transform supported telemetry into a common event structure containing relevant information such as event ID, timestamp, source, event type, and attributes.

### FR-05: Session Reconstruction
The system shall group related events into sessions using documented correlation rules.

### FR-06: Rule-Based Detection
The system shall identify predefined suspicious patterns and generate corresponding detection alerts.

### FR-07: Behavioural Feature Extraction
The system shall extract documented features from reconstructed sessions for further analysis.

### FR-08: Machine Learning Classification
The system shall support behaviour classification through a Random Forest model when a compatible and trusted model artifact is available.

### FR-09: Model Status Reporting
The system shall distinguish between successful predictions, unavailable models, and fallback conditions.

### FR-10: Risk Assessment
The system shall calculate risk scores within the range of 0 to 100 and provide supporting evidence and explanations.

### FR-11: Threat Intelligence Mapping
The system shall suggest candidate MITRE ATT&CK techniques when sufficient evidence supports the mapping.

### FR-12: Escalation Evaluation
The system shall evaluate escalation eligibility using configurable policy rules.

### FR-13: Simulated Escalation
The initial prototype shall display escalation decisions as simulated rather than performing uncontrolled interactions.

### FR-14: Knowledge Retrieval
The RAG module shall retrieve relevant cybersecurity information from its configured knowledge base.

### FR-15: Threat Explanation
The RAG module shall provide understandable explanations of supported threat information.

### FR-16: Security Question Answering
The system shall support cybersecurity questions using retrieved reference information and optional AI-generated responses.

### FR-17: Dashboard Visualization
The frontend shall display available events, alerts, risk assessments, and analysis results.

### FR-18: Testing and Error Handling
The system shall handle invalid inputs and operational errors appropriately. Core components shall have documented tests.

## 5.3 Non-Functional Requirements

Non-functional requirements describe the quality, security, reliability, and operational characteristics of the system.

### 5.3.1 Performance
- The system should process supported telemetry efficiently.
- API requests should avoid unnecessary processing.
- External AI requests should use configured timeouts.
- Resource consumption should remain appropriate for the prototype environment.

### 5.3.2 Security
- The platform must operate in an authorized and controlled environment.
- Credentials and API keys must be stored securely.
- Uploaded log content must never be executed as commands.
- High-interaction services must remain isolated from public networks.
- Access to sensitive information should be restricted.

### 5.3.3 Reliability
- The system should handle invalid or incomplete records gracefully.
- Backend failures should return meaningful error responses.
- The RAG module should provide fallback behaviour when Groq is unavailable.
- Missing model artifacts should be reported accurately.

### 5.3.4 Usability
- The dashboard should provide clear navigation.
- Alerts and risk levels should be understandable.
- Supporting evidence should be accessible.
- Sample and simulated information should be labelled clearly.

### 5.3.5 Maintainability
- The application should use modular components.
- Shared API contracts should be documented.
- Code should follow consistent naming and organization.
- Changes to shared interfaces should be coordinated.

### 5.3.6 Scalability
- The architecture should support additional log sources.
- New detection rules should be extendable.
- The knowledge base should allow additional reference entries.

### 5.3.7 Compatibility
- Backend components should use compatible Python dependencies.
- The frontend should support modern web browsers.
- API communication should follow documented request and response structures.

### 5.3.8 Resource Awareness
- The system should avoid unnecessary resource-intensive operations.
- Expensive analysis and external AI requests should be used selectively.
- The architecture should support controlled escalation policies.

## 5.4 Requirement Priorities

| Priority | Meaning |
|---|---|
| Must Have | Essential for the initial prototype. |
| Should Have | Important but may be refined during development. |
| Could Have | Optional enhancement if time and resources permit. |
| Out of Scope | Not included in the initial prototype. |

## 5.5 Requirement Traceability

Each functional requirement should be associated with its implementing module and corresponding test evidence.

| Requirement | Related Module | Verification Method |
|---|---|---|
| FR-01 | Backend API | Health endpoint test |
| FR-02 | Telemetry Processing | Supported input test |
| FR-04 | Event Processing | Event schema validation |
| FR-05 | Session Management | Session reconstruction test |
| FR-06 | Detection Engine | Detection rule tests |
| FR-08 | ML Module | Model inference test |
| FR-10 | Risk Engine | Risk range and explanation tests |
| FR-11 | Threat Intelligence | Evidence mapping review |
| FR-12 | Escalation Policy | Policy evaluation test |
| FR-14 | RAG Module | Retrieval test |
| FR-16 | RAG Module | Question-answering test |
| FR-17 | Frontend | Dashboard integration test |

## 5.6 Requirement Validation

Requirements shall be validated through:

- Unit testing of individual components.
- Integration testing between backend modules.
- API request and response validation.
- Dashboard functionality checks.
- Controlled sample telemetry.
- Review of security boundaries.
- Documentation of actual test results and limitations.

## 5.7 Conclusion

The functional and non-functional requirements establish a structured foundation for Adaptive Trap development. They help ensure that the platform is modular, understandable, secure, maintainable, and aligned with its prototype objectives.
