
import os
from dataclasses import dataclass


def _get_positive_int(name: str, default: int) -> int:
    """Read a positive integer from an environment variable."""
    value = os.getenv(name, str(default))

    try:
        parsed = int(value)
    except ValueError as exc:
        raise ValueError(
            f"{name} must be a valid integer."
        ) from exc

    if parsed <= 0:
        raise ValueError(
            f"{name} must be greater than zero."
        )

    return parsed


@dataclass(frozen=True)
class Settings:
    """Application settings loaded from environment variables."""

    app_name: str = os.getenv(
        "APP_NAME", "Adaptive Trap API"
    )

    app_env: str = os.getenv(
        "APP_ENV", "development"
    )

    max_upload_bytes: int = _get_positive_int(
        "MAX_UPLOAD_BYTES", 5242880
    )

    r3_module: str = os.getenv(
        "R3_MODULE", ""
    ).strip()

    r4_module: str = os.getenv(
        "R4_MODULE", ""
    ).strip()


settings = Settings()

