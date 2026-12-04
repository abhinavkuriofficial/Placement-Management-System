"""Application status helpers used in the Git branch exercise."""

VALID_APPLICATION_STATUSES = (
    "submitted",
    "under review",
    "shortlisted",
    "rejected",
    "offered",
    "accepted",
)


def normalize_status(status: str) -> str:
    """Normalize and validate an application status label."""
    if not isinstance(status, str):
        raise ValueError("Application status must be text.")
    normalized = " ".join(status.strip().lower().replace("_", " ").split())
    if normalized not in VALID_APPLICATION_STATUSES:
        raise ValueError(f"Unknown application status: {status!r}")
    return normalized
