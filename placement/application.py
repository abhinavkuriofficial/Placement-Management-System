"""Application status helpers used in the Git branch exercise."""

from dataclasses import dataclass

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


_ALLOWED_NEXT = {
    "submitted": {"under review", "rejected"},
    "under review": {"shortlisted", "rejected"},
    "shortlisted": {"offered", "rejected"},
    "offered": {"accepted", "rejected"},
    "accepted": set(),
    "rejected": set(),
}


@dataclass
class Application:
    application_id: str
    student_id: str
    job_id: str
    status: str = "submitted"

    def transition_to(self, target: str) -> None:
        """Move the application along an allowed recruiting status path."""
        current = normalize_status(self.status)
        next_status = normalize_status(target)
        if next_status not in _ALLOWED_NEXT.get(current, set()):
            raise ValueError(f"Invalid application status transition: {current} -> {next_status}")
        self.status = next_status
