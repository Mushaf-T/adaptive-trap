ADAPTIVE TRAP — HACKATHON PROTOTYPE SCOPE
Purpose: Define the first demonstrable, testable implementation of the master Adaptive Trap FYP.
Parent specification: PROJECT_BRIEF.md
Status: Initial scope baseline; feature priority must be reviewed against the event deadline.

1. Prototype objective
Deliver a working defensive monitoring application that demonstrates the core Adaptive Trap analysis pipeline using safe sample/imported telemetry. The prototype must use the long-term project stack and shared contracts so that later FYP work extends rather than replaces it.

2. Selected prototype stack
Layer	Prototype baseline
API	Python, FastAPI
UI	React, TypeScript
Database	PostgreSQL; if unavailable during the first demo, use a clearly documented temporary adapter without changing domain contracts
Processing	pandas
ML	scikit-learn Random Forest baseline
Visualization	Chart.js; React Flow only if it adds clear value
Retrieval assistant	TF-IDF; Groq optional and isolated behind an adapter
Packaging	Docker for local reproducible development
Tests	pytest for backend; frontend tests as practical
Version control	Git and GitHub
FastAPI is an intentional decision that differs from the uploaded event brief’s Flask suggestion. React/TypeScript and PostgreSQL are retained to align with the full FYP architecture.

3. Must-have prototype capabilities
FastAPI application with /health.
Upload and validate supported sample log files (CSV/JSON/TXT only where parser support exists).
Normalize records into the shared event contract.
Reconstruct basic sessions using documented correlation rules.
Run a small, documented set of deterministic rule-based detections.
Extract the initial versioned feature set.
Run a baseline Random Forest inference path using a documented model artifact and feature schema.
Return model output separately from deterministic rule alerts.
Calculate an explainable 0–100 risk score.
Attach candidate MITRE ATT&CK mappings only where evidence supports them.
Evaluate a configurable escalation policy and display the result as SIMULATED.
Persist analysis records in PostgreSQL when the database is available.
Provide a functional React dashboard for upload, analysis, alerts, evidence, score explanation and report view.
Include unit and integration tests for implemented functionality.
4. Optional prototype capabilities
TF-IDF cybersecurity knowledge retrieval.
Groq-powered advisory assistant with graceful fallback.
Additional charts and interactive timelines.
PDF export.
Expanded sample log formats.
Additional detection rules.
The assistant is not part of the detection or escalation decision path. If time is limited, defer optional capabilities rather than compromising core analysis, tests or security.

5. Explicitly out of scope for the prototype
Publicly exposing honeypot or high-interaction services.
Real attacker command execution.
Arbitrary command forwarding to another environment.
Automatic IP blocking or firewall modification.
Unrestricted outbound network access.
Claiming a live high-interaction escalation when only a policy decision is shown.
Claiming model performance without reproducible evaluation.
Treating synthetic logs as real observed attacks.
6. Docker and isolation in the prototype
Docker is used to make the application and local dependencies reproducible and to establish container boundaries. Containerization alone is not proof of complete isolation.

For the prototype:

keep the dashboard/API and supporting services separated where practical;
do not mount sensitive host paths;
do not place secrets in images or source control;
use restrictive network exposure;
do not run attacker-supplied commands;
label escalation output as a simulated policy decision.
The full FYP adds the separately isolated high-interaction Linux VM and the reviewed lab network controls described in PROJECT_BRIEF.md.

7. Prototype ML minimum
The prototype must not merely mention Random Forest in documentation. It must demonstrate a real scikit-learn inference path.

Minimum evidence:

a documented feature schema;
a reproducible training/evaluation script or documented model provenance;
a saved model artifact with version information;
input validation and handling of missing/incompatible features;
an inference result with model version;
evaluation results on a held-out dataset, clearly identifying whether the data is synthetic or curated.
If no defensible labelled dataset is ready, do not fabricate metrics. Keep the model pipeline and interface implemented, mark the classifier as not yet validated, and use an explicitly labelled deterministic fallback only for the demo.

8. Prototype completion criteria
The prototype is ready for demonstration only when:

the app starts using documented commands;
/health returns the agreed response;
a supported sample file can be validated and analyzed;
normalized events and session summaries are visible;
rule alerts include evidence;
the Random Forest path reports its actual status and model version;
risk scores include an explanation;
ATT&CK mappings include rationale;
escalation is visibly labelled simulated;
dashboard actions work;
automated tests have execution evidence;
secrets and sensitive data are absent from the public repository.
9. Feature freeze
After the team-approved feature-freeze time, prioritize bug fixes, tests, documentation and demo reliability. Do not add optional features at the cost of core stability.