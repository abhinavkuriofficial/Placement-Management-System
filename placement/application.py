"""Application status helpers used in the Git branch exercise."""

VALID_APPLICATION_STATUSES = (
    "submitted",
    "under review",
    "shortlisted",
    "rejected",
    "offered",
    "accepted",
)


def validate_application_eligibility(result) -> None:
    """Reject an application when the corresponding eligibility check fails."""
    if not result.eligible:
        reasons = "; ".join(result.reasons) or "The student does not meet the criteria."
        raise ValueError("Application cannot be submitted: " + reasons)


def normalize_status(status: str) -> str:
    """Return a lowercase status label."""
    return status.lower()
