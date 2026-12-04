"""Eligibility rules for fictional placement records."""

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class EligibilityResult:
    eligible: bool
    reasons: tuple[str, ...]


def evaluate_eligibility(student: Any, job: Any) -> EligibilityResult:
    """Check academic thresholds and required skills for a student and job."""
    reasons: list[str] = []

    if student.cgpa < job.minimum_cgpa:
        reasons.append(
            f"CGPA {student.cgpa:.1f} is below the required {job.minimum_cgpa:.1f}."
        )
    if student.backlogs > job.maximum_backlogs:
        reasons.append(
            f"{student.backlogs} active backlogs exceed the limit of {job.maximum_backlogs}."
        )
    missing_skills = sorted(set(job.required_skills) - set(student.skills))
    if missing_skills:
        reasons.append("Missing required skills: " + ", ".join(missing_skills) + ".")

    return EligibilityResult(eligible=not reasons, reasons=tuple(reasons))
