"""Create local notification text for placement application status changes."""

from .application import normalize_status


_MESSAGES = {
    "submitted": "Your placement application was submitted.",
    "under review": "Your placement application is under review.",
    "shortlisted": "You have been shortlisted for the next stage.",
    "rejected": "Your placement application status has been updated.",
    "offered": "You have received a placement offer.",
    "accepted": "Your offer acceptance has been recorded.",
}


def notification_message(status: str) -> str:
    """Return a preview message for a valid application status."""
    return _MESSAGES[normalize_status(status)]
