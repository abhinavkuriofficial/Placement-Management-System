"""Company and job-posting models for the placement project."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Company:
    company_id: str
    name: str
    sector: str
    location: str


@dataclass(frozen=True)
class Job:
    job_id: str
    company_id: str
    title: str
    minimum_cgpa: float
    maximum_backlogs: int
    required_skills: frozenset[str]
    open_positions: int = 1

    def posting_issues(self) -> tuple[str, ...]:
        """Return posting values that should be corrected before publishing."""
        issues: list[str] = []
        if not self.title.strip():
            issues.append("Job title is required.")
        if not 0 <= self.minimum_cgpa <= 10:
            issues.append("Minimum CGPA must be between 0 and 10.")
        if self.maximum_backlogs < 0:
            issues.append("Maximum backlog count cannot be negative.")
        if self.open_positions < 1:
            issues.append("At least one open position is required.")
        return tuple(issues)
