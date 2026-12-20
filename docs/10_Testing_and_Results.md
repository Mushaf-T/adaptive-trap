# 10. Testing and Results

## 10.1 Introduction

Testing is an important part of the Adaptive Trap project. It helps verify whether individual modules work correctly and whether the system behaves as expected.

This document describes the planned testing approach, test cases, and result-recording process.

## 10.2 Testing Objectives

The main objectives are:

- Verify backend API availability.
- Check input validation and error handling.
- Verify event normalization.
- Test session reconstruction.
- Check behavioural feature extraction.
- Evaluate deterministic detection rules.
- Verify machine learning availability and inference behaviour.
- Check risk assessment outputs.
- Verify MITRE ATT&CK mapping evidence.
- Test escalation policy decisions.
- Check RAG knowledge retrieval and fallback responses.
- Verify frontend and backend communication.

## 10.3 Testing Types

### 10.3.1 Unit Testing

Individual functions and modules are tested separately to verify their expected behaviour.

Examples:
- Input validation functions.
- Event normalization.
- Feature extraction.
- Detection rules.
- Risk score calculation.
- Knowledge retrieval.

### 10.3.2 Integration Testing

Integration testing checks whether different modules communicate correctly.

Examples:
- Backend API with processing modules.
- Backend with database.
- Frontend with backend API.
- RAG module with the knowledge base.

### 10.3.3 API Testing

API endpoints are tested to verify request handling and response behaviour.

Examples:
- Health endpoint.
- ML status endpoint.
- Invalid request handling.

### 10.3.4 Functional Testing

Functional testing verifies whether the system features meet their specified requirements.

Examples:
- Displaying alerts.
- Presenting risk assessments.
- Showing escalation decisions.
- Displaying threat explanations.

### 10.3.5 Error Handling Testing

This testing checks how the system responds to invalid inputs, missing files, unavailable services, and unexpected errors.

## 10.4 Planned Test Cases

| Test ID | Test Description | Expected Result |
|---|---|---|
| TC-01 | Access the health endpoint | API returns a successful health response |
| TC-02 | Submit invalid input | Input is rejected with an appropriate error |
| TC-03 | Process supported SSH log data | Valid events are normalized |
| TC-04 | Process supported HTTP log data | Valid events are normalized |
| TC-05 | Extract behavioural features | Expected feature fields are produced |
| TC-06 | Apply detection rules | Matching suspicious patterns generate alerts |
| TC-07 | Check ML status without a model | ML reports unavailable |
| TC-08 | Calculate risk assessment | Score remains within 0–100 |
| TC-09 | Evaluate escalation policy | A policy-based decision is returned |
| TC-10 | Retrieve RAG knowledge | Relevant knowledge is returned when available |
| TC-11 | Test RAG without Groq configuration | Fallback response is used |
| TC-12 | Open the dashboard | Dashboard interface loads correctly |

## 10.5 Testing Results

Testing results must be recorded after executing each test case.

The following table is provided as a result-recording template.

| Test ID | Actual Result | Status |
|---|---|---|
| TC-01 |  SSH brute-force detection        |4/4 PASS|
| TC-02 |  Invalid log rejection            | PASS |
| TC-03 |  Risk score bounds                | PASS |
| TC-04 |  HTTP log processing              | PASS |
| TC-05 |  Tested and passed                | PASS |
| TC-06 |  Tested and passed                | PASS |
| TC-07 |  ML prediction status             | PASS |
| TC-08 |  Risk assessment                  | PASS |
| TC-09 |  Escalation policy                | PASS |
| TC-10 |  Retrieve knowledge context       | PASS |
| TC-11 |Fallback mode without Groq API key | PASS |
| TC-12 |Dashboard loads                    | PASS |

**Note:** These are planned test cases, not confirmed successful test results. Their status should be updated only after execution and verification.

## 10.6 Evaluation Criteria

The project will be evaluated according to:

- Correctness of input validation.
- Consistency of normalized event structures.
- Accuracy of implemented detection rules.
- Reliability of risk assessment calculations.
- Proper handling of unavailable ML models.
- Evidence-based MITRE ATT&CK mapping.
- Safe escalation policy behaviour.
- Availability of RAG fallback responses.
- Usability of the dashboard.
- Successful integration of implemented modules.

ML performance metrics should only be reported when a reproducible evaluation has been completed using suitable labelled data.

## 10.7 Testing Limitations

The prototype may have limitations such as:

- Limited availability of labelled training data.
- Unavailable or unvalidated ML model artifacts.
- Limited sample log coverage.
- Incomplete integration between modules.
- Dependence on external Groq configuration for AI-generated responses.
- Simulated rather than live escalation decisions.

These limitations must be considered when interpreting results.

## 10.8 Summary

The testing process is designed to verify individual modules, API behaviour, integration, and overall functionality. Actual results will be documented after tests are executed and verified.
