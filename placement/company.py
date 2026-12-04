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
