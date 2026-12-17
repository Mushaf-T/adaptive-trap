ADAPTIVE TRAP — MASTER PROJECT BRIEF
Project title: A Resource-Aware Adaptive Hybrid Honeypot for Behaviour-Based Threat Detection and Selective Interaction Escalation
Project type: BS Information Technology Final Year Project
Specification role: Master architecture and long-term project scope
Status: Approved working baseline; changes require team-lead review

1. Project vision
Adaptive Trap is a defensive cybersecurity platform for a controlled laboratory environment. It observes interactions with SSH/Telnet, HTTP and FTP honeypot services, normalizes and reconstructs activity, extracts behavioural features, classifies suspicious behaviour, calculates explainable risk scores, maps relevant activity to MITRE ATT&CK and evaluates whether a session is eligible for controlled escalation.

The system is intended for security observation, analysis and research. It is not an offensive tool and must not be exposed as an uncontrolled service.

2. Objectives
Collect telemetry from multiple honeypot services.
Normalize events into a shared event contract.
Reconstruct related events into sessions.
Extract documented behavioural features.
Use a Random Forest classifier as the ML classification component.
Generate explainable risk scores from 0–100.
Map supported observations to candidate MITRE ATT&CK techniques.
Apply a policy-based selective escalation decision.
Keep any high-interaction environment isolated and under laboratory control.
Provide a monitoring dashboard and auditable analysis records.
Operate within available hardware and deployment resources.
3. Architecture decisions
These decisions define the current baseline:

Backend: FastAPI.
Frontend: React + TypeScript.
Database: PostgreSQL.
Data processing: pandas.
Machine learning: scikit-learn Random Forest.
SSH/Telnet: Cowrie.
HTTP and FTP: custom Python honeypot services.
Visualization: Chart.js and React Flow where useful.
Containerization: Docker.
Lab host baseline: Ubuntu 22.04, subject to compatibility verification.
Isolation controls: Linux firewall and egress restrictions, with a separate isolated Linux VM for approved high-interaction experiments.
Optional assistant capability: TF-IDF retrieval and Groq integration, kept separate from the security decision path.
A technology change requires an explicit architecture decision recorded in docs/ARCHITECTURE_DECISIONS.md.

4. End-to-end workflow
Observe: receive telemetry from approved honeypot services or imported sample logs.
Normalize: convert source-specific records into the shared event schema.
Reconstruct: group related events into sessions using available evidence and bounded time windows.
Extract: calculate documented behavioural features.
Classify: obtain a Random Forest prediction and relevant model metadata.
Score: calculate a separate explainable risk score from evidence and configured weights.
Map: attach candidate MITRE ATT&CK mappings with evidence and confidence/qualification notes.
Decide: evaluate explicit policy rules and risk thresholds.
Escalate selectively: create an auditable decision. Actual high-interaction handling is restricted to the isolated lab environment and must be separately approved.
Present: show events, sessions, alerts, explanations, mappings and decision history in the dashboard.
The ML prediction, risk score and escalation decision are distinct outputs. A model prediction must not silently determine the risk score or authorize escalation by itself.

5. Component responsibilities
5.1 Honeypot services
Cowrie provides SSH/Telnet honeypot telemetry.
Custom Python HTTP and FTP services provide controlled service interaction telemetry.
Services must emit or export records that can be adapted to the shared event contract.
No service may provide uncontrolled access to the host or external networks.
5.2 Ingestion and session processing
Validate incoming records and supported file formats.
Preserve source identity and original event evidence where safe.
Normalize timestamps to timezone-aware UTC.
Handle missing fields explicitly; do not treat missing values as matching values.
Reconstruct sessions using documented correlation rules.
5.3 Feature extraction and ML
Maintain a versioned feature schema.
Train and evaluate a scikit-learn Random Forest using documented, appropriately labelled data.
Clearly distinguish synthetic, curated and observed lab data.
Prevent training/test leakage when splitting data.
Report evaluation metrics and limitations; do not claim accuracy without reproducible test evidence.
Provide a safe fallback when a model artifact is unavailable. The fallback must be labelled as fallback, not as an ML prediction.
5.4 Risk engine
Produce a score in the range 0–100.
Return the indicators, evidence and contribution logic behind each score.
Keep scoring rules configurable and versioned.
Treat the score as a heuristic severity indicator, not a probability.
5.5 MITRE ATT&CK mapping
Map only when observed evidence supports a candidate technique.
Store technique identifier, name, evidence and mapping rationale.
Do not infer a technique solely from an ML label.
5.6 Decision and escalation
Use explicit eligibility rules, configured thresholds and evidence.
Keep decision-making auditable.
Prototype decisions may be simulated and must be labelled.
Actual high-interaction execution is limited to a separately isolated lab VM with approved controls.
No uncontrolled outbound connectivity, host access or execution of arbitrary submitted commands.
5.7 Optional AI knowledge assistant
TF-IDF retrieval and Groq may provide explanations based on curated CISA, NIST, OWASP and MITRE reference material.
The assistant is advisory only.
It must not alter detections, scores, model outputs or escalation decisions.
Retrieved documents and user input are untrusted data.
If the provider is unavailable, core monitoring and analysis must continue.
6. Security and operational requirements
Run only in an authorized, controlled laboratory environment.
Keep honeypot services isolated from sensitive host resources.
Enforce restrictive network egress controls.
Do not expose high-interaction services publicly.
Validate uploads and impose size limits.
Never execute uploaded log content.
Store secrets in environment variables or an approved secret store.
Exclude .env, credentials, private keys and sensitive telemetry from Git.
Sanitize data before sharing or using it in demonstrations.
Log administrative and escalation decisions without recording secrets.
Document resource limits and test on the actual available hardware.
7. Quality requirements
Module boundaries and contracts are documented before implementation.
Unit tests cover parsing, features, classification wrapper, scoring and policy decisions.
Integration tests cover API and database interactions.
Test evidence must identify the test command and result.
Errors must be handled without exposing secrets or stack traces to end users.
Every dashboard control must perform its stated action.
Sample data must be labelled SAMPLE DATA.
Simulated functionality must never be presented as a live capability.
8. Full FYP acceptance direction
The complete system should demonstrate:

telemetry collection from the planned honeypot services;
normalized and reconstructed sessions;
reproducible feature extraction;
a working and evaluated Random Forest classifier;
explainable risk scoring;
evidence-based MITRE ATT&CK candidate mapping;
policy-based selective escalation;
isolated high-interaction lab deployment;
a functional monitoring dashboard;
documented tests, limitations and demonstration evidence.
Exact thresholds, feature definitions, model metrics and escalation policies must be established through implementation and testing, not invented in advance.

9. Relationship to the hackathon prototype
The prototype is the first implementation stage of this same project. It may use a smaller dataset, fewer service integrations and a simulated escalation decision, but it must preserve the master event schema, module boundaries and API design wherever practical.

See PROTOTYPE_SCOPE.md for what is included in the first stage.

10. Change control
Any change to the selected stack, event schema, module interface, security boundary or scope must:

identify the reason;
identify affected modules;
document migration impact;
be reviewed by the project lead;
update the relevant documentation and tests.
This file is the master specification. The prototype scope may narrow implementation order, but it does not silently replace this architecture.