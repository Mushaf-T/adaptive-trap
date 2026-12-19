# 12. Conclusion

## 12.1 Project Conclusion

Adaptive Trap is a resource-aware adaptive hybrid honeypot project designed to support defensive cybersecurity monitoring and suspicious behaviour analysis.

The project focuses on collecting security telemetry, normalizing events, reconstructing activity sessions, extracting behavioural features, identifying suspicious patterns, and producing explainable risk assessments.

It also introduces machine learning inference, MITRE ATT&CK mapping, escalation policy evaluation, and Retrieval-Augmented Generation (RAG) to provide additional context for security analysis.

## 12.2 Overall Approach

The system follows a modular processing approach:

- Observe security telemetry.
- Validate and normalize input data.
- Reconstruct related activity sessions.
- Extract behavioural features.
- Apply detection rules and available ML inference.
- Calculate explainable risk scores.
- Identify relevant MITRE ATT&CK techniques.
- Evaluate escalation policies.
- Generate contextual security explanations.
- Present results through a dashboard.

This approach keeps detection, machine learning predictions, risk assessment, advisory explanations, and escalation decisions as separate responsibilities.

## 12.3 Project Significance

The project demonstrates how different cybersecurity technologies can be combined to support structured security analysis.

Its resource-aware approach aims to reduce unnecessary use of high-interaction environments by evaluating suspicious behaviour before considering further controlled investigation.

The project also emphasizes explainability, modular development, and safe operation within an authorized laboratory environment.

## 12.4 Current Development Status

Adaptive Trap is being developed as a prototype.

The documented architecture, requirements, and module designs describe the intended system. Individual source-code components have been identified, but complete integration and runtime behaviour must be confirmed through testing.

Machine learning performance, live honeypot operation, and real escalation capabilities must not be claimed unless implemented and verified.

## 12.5 Final Remarks

Adaptive Trap provides a foundation for further development of an adaptive and explainable cybersecurity monitoring platform.

Future improvements in data availability, machine learning evaluation, module integration, knowledge retrieval, and controlled laboratory testing can strengthen the system and expand its capabilities.

Overall, the project demonstrates a structured approach to combining honeypot concepts, behavioural analysis, and defensive security intelligence.
