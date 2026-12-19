# 11. Limitations and Future Work

## 11.1 Introduction

Adaptive Trap is being developed as a defensive cybersecurity project for analysing suspicious activity through a resource-aware hybrid honeypot approach.

Like other prototype systems, it has certain technical and operational limitations. This document identifies these limitations and describes possible future improvements.

## 11.2 Current Limitations

### 11.2.1 Limited Log Sources

The prototype focuses on SSH, HTTP, and FTP activity. Other log sources and security event formats may require additional parsers.

### 11.2.2 Limited Dataset Availability

The quality of behavioural analysis and machine learning depends on the availability of suitable and labelled datasets.

A lack of sufficient labelled data can limit reliable model evaluation.

### 11.2.3 Machine Learning Model Availability

The Random Forest inference component requires a valid model artifact and a compatible feature schema.

Without a validated model artifact, ML predictions remain unavailable. No performance metrics should be claimed without reproducible evaluation.

### 11.2.4 Session Reconstruction Constraints

Session reconstruction depends on available identifiers, timestamps, and documented grouping rules.

Incomplete or inconsistent logs may reduce the accuracy of reconstructed sessions.

### 11.2.5 Limited Knowledge Base

The initial RAG knowledge base contains a limited number of cybersecurity topics.

Its coverage and retrieval quality may be improved by adding verified and well-organized security information.

### 11.2.6 External AI Dependency

Groq-based explanations require appropriate configuration and an available external service.

If the service is unavailable, the system must rely on its fallback response.

### 11.2.7 Simulated Escalation

The prototype focuses on evaluating escalation policies rather than performing unrestricted real-world responses.

Any future high-interaction testing must take place in an approved and isolated laboratory environment.

### 11.2.8 Integration and Deployment

The complete system requires further integration and testing to confirm that all modules operate together reliably.

Deployment configurations, access controls, and resource requirements also require verification.

## 11.3 Future Work

The following improvements may be considered in future versions.

### 11.3.1 Additional Log Sources

Support for additional security telemetry sources could improve the coverage of the platform.

### 11.3.2 Improved Machine Learning

Future development may include:

- Larger labelled datasets.
- Feature engineering improvements.
- Model comparison and tuning.
- Reproducible evaluation.
- Model version management.
- Monitoring of prediction quality.

### 11.3.3 Advanced Behavioural Analysis

More advanced session reconstruction and sequence-based behavioural analysis could help identify complex suspicious activity patterns.

### 11.3.4 Expanded Knowledge Base

The cybersecurity knowledge base could be expanded with verified information about additional attack categories, detection techniques, and defensive practices.

### 11.3.5 Improved Dashboard

Future dashboard enhancements may include:

- Advanced filtering and search.
- Detailed event timelines.
- More interactive visualizations.
- Exportable reports.
- Improved alert management.

### 11.3.6 Controlled High-Interaction Integration

A future version may support controlled high-interaction experiments inside a dedicated, isolated laboratory environment.

Such integration would require strict access restrictions, monitoring, and safety controls.

### 11.3.7 Better Security and Deployment

Further improvements may include:

- Authentication and role-based access control.
- More restrictive API configuration.
- Secure deployment practices.
- Better audit logging.
- Resource monitoring.
- Automated testing and deployment pipelines.

## 11.4 Expected Benefits of Future Improvements

These improvements could provide:

- Better detection coverage.
- More reliable behavioural analysis.
- Improved model evaluation.
- More informative threat explanations.
- Better dashboard usability.
- Stronger security controls.
- Easier maintenance and scalability.

## 11.5 Summary

The current prototype provides a foundation for resource-aware security monitoring and behavioural threat analysis. Future development can improve its detection capabilities, machine learning reliability, knowledge retrieval, dashboard experience, and controlled laboratory integration.
