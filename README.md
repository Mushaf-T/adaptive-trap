Adaptive Trap
A Resource-Aware Adaptive Hybrid Honeypot for Behaviour-Based Threat Detection and Selective Interaction Escalation

Adaptive Trap is a defensive cybersecurity project developed in two aligned stages:

Hackathon prototype: a working, resource-conscious implementation of the core monitoring and analysis workflow.
Full FYP system: an expanded laboratory platform integrating honeypot services, behavioural machine learning, explainable risk scoring, threat mapping and controlled selective escalation.
The prototype is not a separate product. Its modules and data contracts are designed to be extended into the full FYP.

Current development baseline
Layer	Selected technology
Backend/API	Python, FastAPI
Frontend	React, TypeScript
Database	PostgreSQL
Data processing	pandas
Machine learning	scikit-learn Random Forest
SSH/Telnet honeypot	Cowrie
HTTP/FTP honeypots	Custom Python services
Retrieval assistant	TF-IDF + optional Groq API
Visualization	Chart.js, React Flow
Isolation	Docker, Linux controls, isolated lab VM
Version control	Git and GitHub
Development stages
PROJECT_BRIEF.md is the master specification for the complete FYP.
PROTOTYPE_SCOPE.md defines the limited, testable first implementation.
docs/MODULE_INTERFACES.md defines module responsibilities and shared contracts.
docs/API_CONTRACTS.md defines frontend/backend API expectations.
docs/TEAM_WORKFLOW.md defines collaboration and review rules.
Core workflow
Observe events → normalize and reconstruct sessions → extract behavioural features → classify behaviour → calculate an explainable risk score → map relevant activity to MITRE ATT&CK → evaluate policy → record an escalation decision.

In the prototype, any escalation demonstration must remain controlled and must not execute attacker-supplied commands or expose external systems. A simulated decision must be labelled as simulated.

Repository rules
Never commit .env, API keys, passwords, private keys or sensitive logs.
Use synthetic/sample data unless data is explicitly authorized and sanitized.
Keep main stable; develop in feature branches and use Pull Requests.
Do not claim a feature is implemented until its tests and evidence exist.
Update the specifications through reviewed changes; do not silently change shared interfaces.
Current status
Documentation and architecture baseline. Application code has not yet been generated.
Dashboard by R5 - Frontend completed 
