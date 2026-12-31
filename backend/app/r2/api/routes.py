
from typing import Any
from uuid import uuid4

from fastapi import APIRouter, File, Form, HTTPException, UploadFile, status

from backend.app.r2.core.config import settings
from backend.app.r2.integrations.r3_adapter import (
    IntegrationUnavailable,
    analyze_with_r3,
)
from backend.app.r2.integrations.r4_adapter import (
    answer_with_r4,
    generate_report_with_r4,
)
from backend.app.r2.schemas.analysis import AnalysisRequest, AssistantQuery
from backend.app.r2.services.csv_validation import validate_csv_content
from backend.app.r2.services.log_normalizer import (
    NormalizationError,
    normalize_csv_content,
)
from backend.app.r2.services.session_reconstruction import (
    SessionReconstructionError,
    reconstruct_sessions,
)

router = APIRouter(prefix="/api/v1")

# Temporary prototype storage.
# Data will be cleared when the API server restarts.
_analysis_store: dict[str, dict] = {}


def success(data: Any) -> dict:
    """Build the standard success response envelope."""
    return {"success": True, "data": data, "error": None}


def failure(code: str, message: str) -> dict:
    """Build the standard error response envelope."""
    return {
        "success": False,
        "data": None,
        "error": {"code": code, "message": message},
    }


@router.post("/logs/parse", tags=["logs"])
async def parse_log(
    file: UploadFile = File(...),
    source_hint: str | None = Form(default=None),
):
    """Validate and normalize an uploaded CSV file."""

    filename = file.filename or ""

    if not filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=status.HTTP_415_UNSUPPORTED_MEDIA_TYPE,
            detail=failure(
                "UNSUPPORTED_FILE_TYPE",
                "Only CSV uploads are currently supported.",
            ),
        )

    content = await file.read(settings.max_upload_bytes + 1)

    if len(content) > settings.max_upload_bytes:
        raise HTTPException(
            status_code=status.HTTP_413_REQUEST_ENTITY_TOO_LARGE,
            detail=failure(
                "FILE_TOO_LARGE",
                "The uploaded file exceeds the configured size limit.",
            ),
        )

    validation = validate_csv_content(content)

    if not validation.valid:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=failure("INVALID_INPUT", "; ".join(validation.errors)),
        )

    try:
        events = normalize_csv_content(content, source_hint)

    except NormalizationError as exc:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail=failure("NORMALIZATION_FAILED", str(exc)),
        )

    return success({
        "validation": {
            "valid": True,
            "headers": validation.headers,
            "row_count": validation.row_count,
        },
        "normalization_status": "completed",
        "normalized_event_count": len(events),
        "normalized_events": events,
        "detection_status": "not_run",
        "message": "Events are normalized. Submit them to the analysis endpoint to run detection.",
    })


@router.post("/analysis", tags=["analysis"])
def create_analysis(payload: AnalysisRequest):
    """Run R3 detection and generate an R4 advisory report."""

    if not payload.events:
        raise HTTPException(
            status_code=422,
            detail=failure(
                "INVALID_INPUT",
                "At least one normalized event is required.",
            ),
        )

    try:
        result = analyze_with_r3(payload.events)

    except IntegrationUnavailable as exc:
        raise HTTPException(
            status_code=503,
            detail=failure("R3_UNAVAILABLE", str(exc)),
        )

    analysis_id = str(uuid4())

    # Generate an advisory report from actual R3 results.
    try:
        report = generate_report_with_r4(result)
    except IntegrationUnavailable as exc:
        report = {
            "status": "unavailable",
            "message": str(exc),
        }

    _analysis_store[analysis_id] = {
        "results": result,
        "report": report,
    }

    return success({
        "analysis_id": analysis_id,
        "analysis_status": "completed",
        "report_status": (
            report.get("status", "unknown")
            if isinstance(report, dict)
            else "completed"
        ),
        "results": result,
    })


@router.get("/analysis/{analysis_id}", tags=["analysis"])
def get_analysis(analysis_id: str):
    """Retrieve a previously processed analysis."""

    stored = _analysis_store.get(analysis_id)

    if stored is None:
        raise HTTPException(
            status_code=404,
            detail=failure(
                "ANALYSIS_NOT_FOUND",
                f"No stored analysis found for ID '{analysis_id}'.",
            ),
        )

    return success({
        "analysis_id": analysis_id,
        "results": stored["results"],
    })


@router.get("/alerts", tags=["alerts"])
def list_alerts(analysis_id: str | None = None):
    """Return alerts from a stored analysis."""

    if analysis_id:
        stored = _analysis_store.get(analysis_id)

        if stored is None:
            raise HTTPException(
                status_code=404,
                detail=failure(
                    "ANALYSIS_NOT_FOUND",
                    f"No stored analysis found for ID '{analysis_id}'.",
                ),
            )

        results = stored["results"]
        alerts = (
            results.get("alerts", [])
            if isinstance(results, dict)
            else []
        )

        return success({
            "analysis_id": analysis_id,
            "alerts": alerts,
            "status": "retrieved",
        })

    return success({
        "analysis_id": None,
        "alerts": [],
        "status": "analysis_id_required",
    })


@router.post("/sessions/reconstruct", tags=["sessions"])
def reconstruct_event_sessions(payload: AnalysisRequest):
    """Group normalized events into attacker sessions."""

    if not payload.events:
        raise HTTPException(
            status_code=422,
            detail=failure(
                "INVALID_INPUT",
                "At least one normalized event is required.",
            ),
        )

    try:
        sessions = reconstruct_sessions(payload.events)

        return success({
            "session_status": "completed",
            "session_count": len(sessions),
            "sessions": sessions,
        })

    except SessionReconstructionError as exc:
        raise HTTPException(
            status_code=422,
            detail=failure("SESSION_RECONSTRUCTION_FAILED", str(exc)),
        )


@router.get("/sessions/{session_id}", tags=["sessions"])
def get_session(session_id: str):
    """Placeholder until session storage is connected."""

    raise HTTPException(
        status_code=404,
        detail=failure(
            "SESSION_NOT_FOUND",
            f"No stored session found for ID '{session_id}'.",
        ),
    )


@router.post("/assistant/query", tags=["assistant"])
def assistant_query(payload: AssistantQuery):
    """Call R4 for advisory answers only."""

    try:
        answer = answer_with_r4(payload.question)

        return success({
            "answer": answer,
            "role": "advisory_only",
        })

    except IntegrationUnavailable as exc:
        raise HTTPException(
            status_code=503,
            detail=failure("R4_UNAVAILABLE", str(exc)),
        )


@router.get("/reports/{analysis_id}", tags=["reports"])
def get_report(analysis_id: str):
    """Retrieve the RAG report generated for an analysis."""

    stored = _analysis_store.get(analysis_id)

    if stored is None:
        raise HTTPException(
            status_code=404,
            detail=failure(
                "REPORT_NOT_FOUND",
                f"No report found for analysis ID '{analysis_id}'.",
            ),
        )

    results = stored["results"]

    risk_assessment = (
        results.get("risk_assessment")
        if isinstance(results, dict)
        else None
    )

    return success({
        "analysis_id": analysis_id,
        "report": stored["report"],
        "original_risk_assessment": risk_assessment,
    })
