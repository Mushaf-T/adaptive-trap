from typing import Any
from uuid import uuid4

from fastapi import APIRouter, File, Form, HTTPException, UploadFile, status

from backend.app.r2.core.config import settings
from backend.app.r2.integrations.r3_adapter import (
    IntegrationUnavailable,
    analyze_with_r3,
)
from backend.app.r2.integrations.r4_adapter import answer_with_r4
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
        "detection_status": "not_connected",
        "warning": "R3 detection module is not configured.",
    })


@router.post("/analysis", tags=["analysis"])
def create_analysis(payload: AnalysisRequest):
    """Send normalized events to the R3 detection engine."""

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

        return success({
            "analysis_id": str(uuid4()),
            "analysis_status": "completed",
            "results": result,
        })

    except IntegrationUnavailable as exc:
        raise HTTPException(
            status_code=503,
            detail=failure("R3_UNAVAILABLE", str(exc)),
        )


@router.get("/analysis/{analysis_id}", tags=["analysis"])
def get_analysis(analysis_id: str):
    """Placeholder until analysis persistence is connected."""

    raise HTTPException(
        status_code=404,
        detail=failure(
            "ANALYSIS_NOT_FOUND",
            f"No stored analysis found for ID '{analysis_id}'.",
        ),
    )


@router.get("/alerts", tags=["alerts"])
def list_alerts(analysis_id: str | None = None):
    """Placeholder until R3 alert storage is connected."""

    return success({
        "analysis_id": analysis_id,
        "alerts": [],
        "status": "not_persisted",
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
    """Placeholder until report generation is connected."""

    raise HTTPException(
        status_code=404,
        detail=failure(
            "REPORT_NOT_FOUND",
            f"No report found for analysis ID '{analysis_id}'.",
        ),
    )
