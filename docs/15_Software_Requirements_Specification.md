# Software Requirements Specification (SRS)

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) defines the functional and non-functional requirements of Adaptive Trap, a resource-aware adaptive hybrid honeypot designed for behaviour-based threat detection and selective interaction escalation.

### 1.2 Project Scope
The system focuses on collecting, processing, analysing and presenting suspicious SSH and web activity. It aims to reconstruct attacker behaviour, assess risk and support controlled interaction decisions in an authorized laboratory environment.

### 1.3 Intended Audience
- Project development team
- Project supervisor and evaluator
- Cybersecurity students and researchers
- System testers and administrators

## 2. Overall Description

### 2.1 Product Perspective
Adaptive Trap is a defensive cybersecurity prototype consisting of log-processing components, behavioural analysis, risk assessment, an API layer and an analyst-facing dashboard.

### 2.2 Product Functions
- Collect and process SSH and web logs.
- Normalize events into a consistent structure.
- Reconstruct related events into sessions.
- Extract behavioural features.
- Identify suspicious activity.
- Calculate and display risk information.
- Support selective and controlled interaction escalation.
- Provide advisory knowledge retrieval through RAG.

### 2.3 User Classes
- **Administrator:** Manages and monitors the prototype.
- **Security Analyst:** Reviews events, sessions, risk information and system findings.
- **Developer/Tester:** Tests modules, APIs and system behaviour.

### 2.4 Operating Environment
The intended development environment includes Python-based backend services, React with TypeScript for the frontend, PostgreSQL for data storage and Docker for deployment support. Ubuntu 22.04 compatibility is a target for verification.

## 3. Functional Requirements

**FR-01: Log Processing**  
The system shall support processing of SSH and web log records.

**FR-02: Event Normalization**  
The system shall convert supported log records into a consistent event structure.

**FR-03: Session Reconstruction**  
The system shall group related events to support behavioural analysis.

**FR-04: Feature Extraction**  
The system shall extract relevant behavioural features from processed events.

**FR-05: Suspicious Activity Detection**  
The system shall identify suspicious patterns using available detection logic.

**FR-06: Risk Assessment**  
The system shall calculate or present risk information based on relevant behavioural signals.

**FR-07: Interaction Decision**  
The system shall support selective interaction decisions according to defined conditions and safety boundaries.

**FR-08: Advisory Knowledge Retrieval**  
The system shall retrieve relevant defensive knowledge to provide contextual explanations. RAG shall remain advisory and shall not independently authorize escalation or modify risk scores.

**FR-09: Dashboard Presentation**  
The system shall present relevant events, findings and risk information through an analyst-facing interface.

**FR-10: API and Health Monitoring**  
The system shall provide API functionality and a health endpoint for service monitoring.

## 4. Non-Functional Requirements

**NFR-01: Performance**  
The system should process supported events efficiently within the available prototype resources.

**NFR-02: Security**  
The system shall operate within authorized and controlled environments.

**NFR-03: Reliability**  
The system should handle supported input records consistently and report processing errors appropriately.

**NFR-04: Maintainability**  
The system should use modular components that can be tested and maintained independently.

**NFR-05: Usability**  
The dashboard should present information in a clear and understandable manner.

**NFR-06: Scalability**  
The architecture should allow future expansion of log sources and analysis modules.

**NFR-07: Compatibility**  
The system should support its documented development environment and undergo compatibility verification.

**NFR-08: Safety**  
High-interaction components must remain isolated. The prototype shall not execute arbitrary commands or expose uncontrolled interaction services publicly.

## 5. External Interface Requirements

### 5.1 User Interface
The frontend should provide an analyst-facing dashboard for reviewing processed activity, findings and risk information.

### 5.2 Software Interfaces
The system uses an API layer to connect frontend and backend functionality. PostgreSQL is intended for persistent data storage.

### 5.3 Communication Interfaces
Internal communication between application components shall use documented API interfaces.

## 6. Data Requirements

The system may process:
- SSH activity logs
- Web activity logs
- Normalized event records
- Reconstructed sessions
- Extracted behavioural features
- Detection findings
- Risk assessment results
- Escalation decision records

## 7. Constraints and Assumptions

- The project is a controlled cybersecurity prototype.
- Testing must take place in an authorized laboratory environment.
- High-interaction components must be isolated.
- Model performance must not be claimed without reproducible evaluation.
- RAG is advisory only.
- Simulated responses must be clearly identified as simulated.
- Actual implementation status must be verified before claiming a feature is operational.

## 8. Acceptance Criteria

The prototype will be considered to meet its documented objectives when:
1. Supported SSH and web logs can be processed.
2. Events can be normalized into a consistent structure.
3. Related events can be reconstructed into sessions.
4. Behavioural features can be extracted.
5. Detection and risk information can be presented.
6. Interaction decisions respect the defined safety boundaries.
7. The dashboard can display relevant findings.
8. Core functionality can be demonstrated and tested.

## 9. Limitations and Future Enhancements

Future work may include improved detection models, broader log-source support, more extensive evaluation datasets, enhanced dashboard analytics and additional controlled testing.

## 10. Conclusion

This SRS defines the intended requirements and operating boundaries of Adaptive Trap. It provides a reference for development, testing, documentation and evaluation of the defensive cybersecurity prototype.
