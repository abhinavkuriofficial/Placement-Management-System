"""Student profile model for the placement project."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Student:
    student_id: str
    name: str
    email: str
    cgpa: float
    backlogs: int
    skills: frozenset[str]

    def profile_issues(self) -> tuple[str, ...]:
        """Return profile data issues that should be fixed before applying."""
        issues: list[str] = []
        if not self.student_id.strip():
            issues.append("Student ID is required.")
        if not self.name.strip():
            issues.append("Student name is required.")
        if "@" not in self.email:
            issues.append("A valid email address is required.")
        if not 0 <= self.cgpa <= 10:
            issues.append("CGPA must be between 0 and 10.")
        if self.backlogs < 0:
            issues.append("Backlog count cannot be negative.")
        return tuple(issues)
