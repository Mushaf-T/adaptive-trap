# 7. Module Descriptions

## 7.1 Introduction

Adaptive Trap is divided into multiple modules. Each module performs a specific responsibility in the process of collecting, analyzing, and presenting suspicious activity.

The modules are designed to work together while keeping detection, risk assessment, machine learning, and advisory explanations separate.

## 7.2 Input and Log Collection Module

**Purpose:** To receive security telemetry and log data for analysis.

**Responsibilities:**
- Accept supported log files and sample telemetry.
- Validate file types and input formats.
- Reject invalid or unsupported input.
- Pass valid records to the normalization module.

**Expected Output:** Validated input records.

## 7.3 Event Normalization Module

**Purpose:** To convert different log formats into a common event structure.

**Responsibilities:**
- Extract relevant fields from supported logs.
- Standardize timestamps and event attributes.
- Identify event sources such as SSH, HTTP, and FTP.
- Produce normalized events.

**Expected Output:** Structured normalized security events.

## 7.4 Session Reconstruction Module

**Purpose:** To group related events into meaningful activity sessions.

**Responsibilities:**
- Group events using available session identifiers and documented rules.
- Maintain the relationship between related events.
- Prepare session data for behavioural analysis.

**Expected Output:** Reconstructed activity sessions.

## 7.5 Behavioural Feature Extraction Module

**Purpose:** To extract measurable features from reconstructed sessions.

**Responsibilities:**
- Count failed and successful SSH login attempts.
- Identify HTTP error and login-failure patterns.
- Count FTP login failures.
- Extract relevant suspicious activity indicators.
- Prepare features according to the defined feature schema.

**Expected Output:** Structured behavioural feature records.

## 7.6 Detection and Classification Module

**Purpose:** To identify suspicious behaviour using detection rules and the machine learning inference path.

**Responsibilities:**
- Apply deterministic detection rules.
- Identify suspicious activity patterns.
- Support Random Forest model inference when a valid model artifact is available.
- Report classifier availability and limitations.

**Expected Output:** Detection alerts and, when available, a separate ML prediction.

## 7.7 Risk Assessment Module

**Purpose:** To calculate an explainable risk score for detected activity.

**Responsibilities:**
- Evaluate relevant behavioural indicators.
- Produce a risk score between 0 and 100.
- Assign a risk level according to documented thresholds.
- Provide reasons supporting the assessment.

The risk score is separate from the machine learning prediction.

**Expected Output:** Risk assessment with score, level, and explanation.

## 7.8 MITRE ATT&CK Mapping Module

**Purpose:** To associate detected behaviour with relevant MITRE ATT&CK techniques.

**Responsibilities:**
- Review available detection evidence.
- Identify potentially relevant techniques.
- Record technique identifiers where supported.
- Avoid assigning techniques without sufficient evidence.

**Expected Output:** Evidence-supported MITRE ATT&CK mapping candidates.

## 7.9 Escalation Policy Module

**Purpose:** To evaluate whether an activity meets the defined criteria for further investigation or controlled lab escalation.

**Responsibilities:**
- Evaluate risk and policy conditions.
- Apply documented escalation thresholds.
- Record the decision and its reason.
- Keep prototype escalation decisions simulated unless an approved isolated lab workflow is implemented.

**Expected Output:** Escalation policy decision.

## 7.10 RAG and Knowledge Retrieval Module

**Purpose:** To provide contextual security explanations and recommendations.

**Responsibilities:**
- Retrieve relevant information from the cybersecurity knowledge base.
- Explain detected threat categories.
- Provide general defensive recommendations.
- Use Groq when configured and available.
- Provide fallback responses when the external AI service is unavailable.

RAG is an advisory component. It does not independently change risk scores or authorize escalation.

**Expected Output:** Contextual threat explanation and defensive recommendations.

## 7.11 Backend API Module

**Purpose:** To connect processing modules and provide API endpoints to the frontend.

**Responsibilities:**
- Provide the FastAPI application.
- Expose the health endpoint.
- Handle supported API requests and responses.
- Coordinate available analysis modules.
- Apply input validation and error handling.

**Expected Output:** API responses for the dashboard and other clients.

## 7.12 Database Module

**Purpose:** To store relevant project data and analysis results.

**Responsibilities:**
- Store normalized events and related records when persistence is configured.
- Maintain detection and risk assessment records.
- Store escalation decisions and timestamps.
- Support retrieval of historical analysis data.

**Expected Output:** Persistent and organized project records.

## 7.13 Frontend Dashboard Module

**Purpose:** To present analysis results through a user-friendly interface.

**Responsibilities:**
- Display system and API status.
- Present security events and detection alerts.
- Show risk scores and classifications.
- Display MITRE ATT&CK mapping candidates.
- Present escalation decisions and advisory explanations.
- Provide understandable summaries and visualizations.

**Expected Output:** An interactive security monitoring dashboard.

## 7.14 Module Integration

The modules follow a logical processing sequence:

1. Input and log collection
2. Input validation
3. Event normalization
4. Session reconstruction
5. Behavioural feature extraction
6. Detection and classification
7. Risk assessment
8. MITRE ATT&CK mapping
9. Escalation policy evaluation
10. RAG-based advisory explanation
11. Backend API response
12. Database storage and dashboard presentation

The exact integration status of each module will be confirmed through implementation and testing.

## 7.15 Summary

The modular structure separates the responsibilities of data processing, detection, risk assessment, advisory intelligence, and presentation. This design supports maintainability, testing, and future improvements while keeping security decisions explainable and controlled.
