# 3. Project Scope

## 3.1 Introduction

This document defines the scope of Adaptive Trap, including the features, functionalities, boundaries, and development priorities of the project.

Adaptive Trap is designed as a resource-aware adaptive hybrid honeypot platform for behaviour-based threat detection and selective interaction escalation.

The project is being developed in stages, beginning with a controlled prototype and progressing toward the broader system vision.

## 3.2 In-Scope Features

The following capabilities are included in the overall project scope:

### 3.2.1 Telemetry Collection
- Collect security-related events from supported honeypot services and log sources.
- Support SSH, Telnet, HTTP, and FTP telemetry in the planned architecture.
- Allow controlled sample or imported log data for prototype analysis.

### 3.2.2 Event Normalization
- Validate incoming event records.
- Convert supported input formats into a shared event structure.
- Preserve timestamps, source information, and relevant event attributes.

### 3.2.3 Session Reconstruction
- Group related events into sessions.
- Use documented correlation rules.
- Maintain references between sessions and their associated events.

### 3.2.4 Behavioural Analysis
- Extract documented behavioural features.
- Identify suspicious patterns through rule-based detection.
- Support machine learning-based behaviour classification.

### 3.2.5 Risk Assessment
- Calculate explainable risk scores from 0 to 100.
- Display risk levels and supporting evidence.
- Maintain separation between model predictions and risk assessment.

### 3.2.6 Threat Intelligence Mapping
- Identify candidate MITRE ATT&CK techniques.
- Include technique identifiers and supporting rationale.
- Avoid unsupported or evidence-free mappings.

### 3.2.7 Selective Escalation
- Evaluate escalation eligibility through configurable policies.
- Maintain auditable decision records.
- Simulate escalation decisions within the initial prototype.

### 3.2.8 Knowledge-Based Threat Explanation
- Retrieve relevant cybersecurity information using TF-IDF.
- Generate explanations through optional Groq integration.
- Provide fallback responses when the external AI service is unavailable.

### 3.2.9 Dashboard
- Display security events and alerts.
- Present risk assessments and explanations.
- Provide visualization of available analysis results.
- Support user interaction with the analysis interface.

## 3.3 Prototype Scope

The initial prototype focuses on demonstrating the core analysis workflow using controlled sample or imported telemetry.

Its planned capabilities include:

- FastAPI health endpoint.
- Supported log input and validation.
- Event normalization.
- Basic session reconstruction.
- Rule-based detection.
- Initial behavioural feature extraction.
- Random Forest inference pathway.
- Explainable risk assessment.
- Candidate MITRE ATT&CK mapping.
- Simulated escalation decisions.
- Knowledge-based threat explanations.
- Centralized React dashboard.
- Testing of core components.

Actual completion of individual capabilities will be established through implementation and testing evidence.

## 3.4 Full Project Scope

The broader project vision extends beyond the initial prototype.

It includes:

- Low-interaction honeypot services using Cowrie and custom Python-based HTTP/FTP services.
- Session-based behavioural analysis.
- Evaluated machine learning classification.
- Explainable risk scoring.
- Evidence-based threat intelligence mapping.
- Policy-controlled selective escalation.
- A separately isolated high-interaction laboratory environment.
- Centralized security monitoring and reporting.

## 3.5 Out-of-Scope Features

The following features are excluded from the initial prototype:

- Public deployment of high-interaction honeypots.
- Execution of arbitrary commands from suspicious users.
- Unrestricted forwarding of attacker activity.
- Automatic firewall or IP blocking.
- Unrestricted outbound network connectivity.
- Real-world attacker interaction.
- Claims of machine learning performance without reproducible evaluation.
- Claims of live escalation when only simulated decisions are available.

## 3.6 Security and Safety Boundaries

Adaptive Trap is intended for authorized and controlled cybersecurity research and demonstration.

The project follows these boundaries:

- Use controlled sample data and authorized telemetry.
- Keep high-interaction experiments separate from the prototype.
- Restrict network access and outbound connectivity.
- Avoid executing commands contained in uploaded log files.
- Protect credentials and API keys using environment variables.
- Do not commit secrets or sensitive data to GitHub.
- Maintain clear records of analysis and escalation decisions.

## 3.7 Assumptions and Dependencies

The project depends on:

- Python and the selected backend libraries.
- React and TypeScript for the frontend.
- PostgreSQL for persistent storage.
- Valid and supported telemetry formats.
- A documented behavioural feature schema.
- A trusted machine learning model artifact when inference is enabled.
- A valid Groq API key when external AI functionality is used.

Some integrations may remain optional or unavailable during prototype development.

## 3.8 Scope Limitations

The quality of analysis depends on the availability and quality of input telemetry, detection rules, knowledge-base content, and model data.

The initial knowledge base provides limited cybersecurity reference information. Machine learning results require appropriate training data and evaluation before performance claims can be made.

The prototype demonstrates selected capabilities and should not be considered a production-ready security monitoring or incident-response platform.
