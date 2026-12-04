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
