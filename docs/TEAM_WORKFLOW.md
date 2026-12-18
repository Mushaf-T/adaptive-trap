TEAM WORKFLOW --- ADAPTIVE TRAP
This document defines collaboration rules and responsibility structures for the Adaptive Trap hackathon prototype and the full FYP.
The hackathon has six participant roles (R1--R6). The full FYP has a separate four-member responsibility structure. These two structures must not be treated as the same team allocation.
1. Collaboration Model
The GitHub repository is the shared source of truth for project code and documentation.
Team members work on assigned feature branches.
The main branch must remain stable and contain reviewed, integrated work only.
Shared interfaces, schemas and API contracts must be agreed before dependent modules are integrated.
The project lead coordinates cross-module changes and approves changes to shared contracts.
Team members must communicate blockers, interface changes and incomplete work before integration.
Hackathon work should follow the accepted prototype scope; it must not be presented as completed full-FYP functionality.
2. Hackathon Team --- Six Participant Roles
The following six roles represent the hackathon responsibility structure supplied by the project team.
R1 --- Lead: Architecture, integration and final verification.
R2 --- Backend: FastAPI, API and deployment.
R3 --- Detection: Parsing, detection, risk and escalation.
R4 --- AI/RAG: Knowledge base, retrieval and optional Groq integration.
R5 --- Frontend/QA: Dashboard, integration and testing.
R6 --- Documentation: PRD, README, slides and demo.
Role boundaries and coordination
R1 --- Lead
Maintains the agreed architecture and project direction.
Coordinates integration across the six roles.
Reviews changes to shared schemas, module interfaces and API contracts.
Coordinates ownership and integration of cross-cutting requirements, including the required Random Forest inference path.
Performs final project verification and checks that demo claims match implemented functionality.
R2 --- Backend
Implements the FastAPI backend and agreed API endpoints.
Follows API_CONTRACTS.md and MODULE_INTERFACES.md.
Coordinates backend deployment and configuration.
Does not move detection, ML, risk-scoring or policy business logic into API routes.
R3 --- Detection
Works on supported log parsing and normalization.
Implements or integrates detection rules.
Works on explainable risk scoring and escalation-policy evaluation.
Keeps rule alerts, model predictions, risk assessments and escalation decisions as separate outputs.
Ensures prototype escalation remains simulated.
R4 --- AI/RAG
Works on the knowledge base and retrieval functionality.
Implements optional advisory assistant functionality when included in the approved prototype scope.
May evaluate Groq as an optional provider, subject to availability, limits and privacy review.
Must not make a paid external API mandatory for core project functionality.
The assistant must remain advisory and must not modify detection, risk or escalation outputs.
R5 --- Frontend/QA
Develops the React/TypeScript dashboard.
Integrates the frontend with approved FastAPI contracts.
Tests dashboard behaviour and frontend/backend integration.
Reports defects with reproducible steps and relevant evidence.
R6 --- Documentation
Maintains the PRD/project documentation, README and presentation slides.
Prepares the demo flow and supporting material.
Ensures documentation and demo statements accurately describe implemented features and known limitations.
Does not claim simulated or unavailable functionality as fully implemented.
Random Forest coordination
Random Forest inference is a required prototype component under the accepted architecture decisions. The supplied six-role chart does not identify a separate Random Forest role. Therefore, R1 coordinates its implementation ownership and integration with the relevant contributor before work begins. The ML requirement must not be silently omitted or represented by the optional RAG assistant.
3. Full FYP Team --- Four-Member Responsibility Baseline
This is the separate full-FYP team structure.
IGL / Project Lead: Architecture, integration, Random Forest/ML component and API coordination.
Fragger: Backend implementation support and Docker/containerization.
Supporter: PostgreSQL schema, database access layer and data integrity.
Scouter: React/TypeScript frontend and dashboard.
Responsibilities may overlap for reviews and integration, but module ownership must be clear before parallel development.
The project lead approves changes to shared contracts, schemas and architecture.
The four-member FYP allocation remains the ownership baseline for extending the prototype into the full FYP. Hackathon roles R1--R6 do not automatically replace or redefine these responsibilities.
4. Branch Naming
Use descriptive feature branches. Examples:
feature/log-ingestion
feature/session-reconstruction
feature/random-forest
feature/detection-rules
feature/risk-engine
feature/mitre-mapping
feature/escalation-policy
feature/database
feature/frontend-dashboard
feature/assistant-retrieval
feature/docker-isolation
fix/api-validation
docs/project-specifications
Each contributor should work on the branch assigned for their task. Avoid multiple contributors making conflicting changes to the same files without coordination.
5. Pull Request Workflow
Pull or fetch the latest main.
Create or update the assigned feature branch.
Read the master brief and relevant interface/API documentation.
Confirm the task scope and expected inputs/outputs before implementation.
Implement only the agreed scope.
Run relevant tests locally.
Record actual test results; do not report tests that were not run.
Commit focused changes with clear messages.
Push the feature branch.
Open a Pull Request describing the changes, affected interfaces and test evidence.
Obtain review and resolve feedback.
Merge into main only after approval.
Do not commit unfinished or unreviewed experimental work directly to main.
6. Commit Message Examples
Use short messages that describe the change:
docs: add master project brief
docs: define API contracts
feat: add normalized event schema
feat: implement log parser
feat: add random forest inference
test: cover risk score boundaries
fix: validate unsupported upload format
7. Repository Security
Never commit:
.env files containing real configuration secrets;
API keys, passwords or access tokens;
private keys or credentials;
sensitive or identifiable logs;
unapproved datasets or files with unclear licensing;
machine-specific secrets or private local configuration.
Use .env.example with placeholder values only.
Before committing or opening a Pull Request, review changed files for secrets, sensitive data, licensing concerns and unintended generated files.
Treat uploaded logs and other input files as untrusted data. Follow the documented upload-validation and safe-processing requirements.
8. Definition of Done
A task is complete only when:
its scope and interface are clear;
implementation is present;
relevant tests have actually run;
actual test results are recorded;
sample input/output is provided where required by the module interface;
documentation is updated when behaviour or contracts change;
no secrets or sensitive data are included;
the Pull Request has been reviewed and approved;
known limitations and unavailable functionality are clearly reported.
A task is not complete merely because code has been generated, uploaded or committed.
9. Shared Project References
All contributors must use the current approved versions of:
README.md
PROJECT_BRIEF.md
PROTOTYPE_SCOPE.md
docs/MODULE_INTERFACES.md
docs/API_CONTRACTS.md
docs/ARCHITECTURE_DECISIONS.md
docs/TEAM_WORKFLOW.md
If two documents appear inconsistent, do not silently choose one or change an interface independently. Raise the conflict with the project lead and document the approved resolution.
Document status: Team collaboration baseline
Project: Adaptive Trap
Hackathon responsibility structure: Six roles (R1--R6)
Full FYP responsibility structure: Four members
Related documents: PROJECT_BRIEF.md, PROTOTYPE_SCOPE.md, MODULE_INTERFACES.md, API_CONTRACTS.md, ARCHITECTURE_DECISIONS.md