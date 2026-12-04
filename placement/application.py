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
    """Return a lowercase status label."""
    return status.lower()
