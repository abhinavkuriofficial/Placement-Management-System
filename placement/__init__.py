"""Educational placement management domain model."""

from .eligibility import EligibilityResult, evaluate_eligibility
from .notifications import notification_message

__all__ = ["EligibilityResult", "evaluate_eligibility", "notification_message"]
