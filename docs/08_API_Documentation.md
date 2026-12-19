# 8. API Documentation

## 8.1 Introduction

Adaptive Trap uses FastAPI as its backend framework. The API provides communication between the frontend dashboard and backend processing modules.

This document describes the currently identified API endpoints and the expected API structure.

## 8.2 Base URL

During local development, the API is expected to run on:

`http://localhost:8000`

The actual URL may change depending on the deployment configuration.

## 8.3 Health Check Endpoint

**Endpoint:** `/health`

**Method:** GET

**Purpose:** Checks whether the backend API is responding.

**Example Request:**

`GET http://localhost:8000/health`

**Expected Response:**

```json
{
  "status": "ok"
}
```

The exact response fields should be confirmed against the implemented API response schema.

## 8.4 Machine Learning Status Endpoint

**Endpoint:** `/api/v1/ml/status`

**Method:** GET

**Purpose:** Checks the availability of the Random Forest inference component.

**Responsibilities:**
- Check whether a model artifact is available.
- Attempt to load the configured model.
- Report whether ML inference is available.
- Return a limitation message if no validated model artifact is loaded.

**Important:** An unavailable model must not be reported as a successful prediction.

## 8.5 Analysis Data Contract

The backend defines shared data structures for communication between modules.

The identified schemas include:

- **APIError:** Represents API error information.
- **APIResponse:** Provides a standard API response structure.
- **NormalizedEvent:** Represents a normalized security event.
- **DetectionAlert:** Represents a detection alert.
- **ModelResult:** Represents a machine learning result.
- **RiskAssessment:** Represents a risk score between 0 and 100.
- **EscalationDecision:** Represents an escalation policy decision.
- **AnalysisRequest:** Represents analysis input for supported SSH, HTTP, and FTP log data.

These schemas provide a common structure for module integration.

## 8.6 Error Handling

The API should handle errors such as:

- Invalid request data.
- Unsupported input formats.
- Missing required fields.
- Unavailable machine learning model.
- Database connection failures.
- Unexpected internal errors.

Error responses should provide useful messages without exposing credentials, secrets, or internal system details.

## 8.7 API Security Considerations

The following security practices should be followed:

- Validate all incoming data.
- Restrict CORS origins before deployment.
- Avoid exposing secret keys in API responses.
- Store credentials in environment variables.
- Apply appropriate request and file-size limits.
- Keep high-interaction environments isolated.

## 8.8 Current Implementation Status

The documented code structure identifies a FastAPI health endpoint, an ML status endpoint, and shared Pydantic contracts.

The availability of these routes in source code does not by itself confirm that they have been successfully executed or integrated.

Further endpoint testing is required to verify actual responses and complete API behaviour.

## 8.9 Future API Enhancements

Possible future improvements include:

- Log upload and validation endpoints.
- Security event analysis endpoint.
- Detection alert retrieval.
- Risk assessment retrieval.
- Escalation decision history.
- Dashboard analytics endpoints.
- API authentication and role-based access control.

## 8.10 Summary

The API layer provides the communication foundation for Adaptive Trap. FastAPI endpoints and shared schemas support integration between the backend, analysis modules, database, and frontend dashboard.
