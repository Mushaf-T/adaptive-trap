# 2. Problem Statement and Objectives

## 2.1 Problem Statement

Modern computer systems and web applications face various cybersecurity threats, including unauthorized login attempts, suspicious network activities, reconnaissance, and attempts to access restricted resources.

Traditional monitoring approaches may generate large volumes of security events without providing sufficient context to understand the behaviour behind those events. This makes it challenging for administrators to identify important threats, prioritize security alerts, and make informed decisions.

There is a need for a centralized and resource-aware security monitoring solution that can analyze suspicious behaviour, correlate related events, assess potential risks, and provide understandable security insights.

Adaptive Trap addresses this problem through a hybrid honeypot architecture combined with behavioural analysis, machine learning, explainable risk assessment, and knowledge-based threat explanations.

## 2.2 Main Objective

The main objective of Adaptive Trap is to develop a resource-aware cybersecurity platform that monitors and analyzes suspicious activities, identifies potentially malicious behaviour, assesses associated risks, and presents meaningful security information through a centralized dashboard.

## 2.3 Specific Objectives

The specific objectives of the project are:

1. **Security Event Collection:** Collect security-related events from supported telemetry sources.

2. **Event Normalization:** Convert different log formats into a common and structured event format.

3. **Session Reconstruction:** Group related events to understand activity within individual sessions.

4. **Behavioural Feature Extraction:** Extract useful features from security events for behavioural analysis.

5. **Rule-Based Detection:** Identify suspicious patterns using predefined detection rules.

6. **Machine Learning Classification:** Develop a Random Forest baseline for classifying behavioural patterns.

7. **Risk Assessment:** Calculate risk scores between 0 and 100 using documented and explainable scoring criteria.

8. **Threat Intelligence Mapping:** Associate suspicious activities with relevant MITRE ATT&CK techniques when sufficient evidence is available.

9. **Selective Escalation:** Evaluate escalation eligibility through configurable policies while keeping prototype decisions simulated.

10. **Knowledge-Based Explanations:** Use a Retrieval-Augmented Generation (RAG) module to retrieve cybersecurity information and explain detected threats.

11. **Centralized Dashboard:** Provide an interface for viewing security events, alerts, risk assessments, and analysis results.

12. **System Evaluation:** Test the system's major components and document their functionality, limitations, and results.

## 2.4 Project Goals

The project aims to achieve the following goals:

- Improve visibility into suspicious activities.
- Support contextual analysis of related security events.
- Provide understandable and explainable threat assessments.
- Reduce unnecessary escalation through policy-based decisions.
- Maintain a modular and extensible architecture.
- Ensure that security analysis takes place within a controlled environment.

## 2.5 Expected Benefits

The expected benefits of Adaptive Trap include:

- Better organization of security telemetry.
- Improved understanding of suspicious behaviour.
- More meaningful prioritization of alerts.
- Explainable risk assessment.
- Easier visualization of security analysis.
- A foundation for future adaptive honeypot development.

## 2.6 Success Criteria

The project will be evaluated against the following criteria:

| Area | Success Criterion |
|---|---|
| Event Processing | Supported sample logs can be processed into normalized events. |
| Session Analysis | Related events can be grouped using documented rules. |
| Detection | Defined suspicious patterns can generate alerts. |
| Machine Learning | The classification pipeline can report its actual model status. |
| Risk Assessment | Risk scores remain within the 0–100 range and include explanations. |
| Threat Mapping | MITRE mappings include supporting evidence. |
| Escalation | Prototype escalation decisions are clearly marked as simulated. |
| RAG | Relevant knowledge-base information can be retrieved for explanations. |
| Dashboard | Available analysis results can be displayed clearly. |
| Testing | Test outcomes and known limitations are documented. |

**Note:** These criteria describe the intended evaluation targets. They do not imply that every feature has already been implemented or successfully tested.
