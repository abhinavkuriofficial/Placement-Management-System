"""Run a fictional end-to-end placement eligibility demonstration."""

from .company import Company, Job
from .eligibility import evaluate_eligibility
from .student import Student


def main() -> None:
    company = Company(
        company_id="CMP-020",
        name="Northstar Analytics",
        sector="Data and software services",
        location="Bengaluru, India",
    )
    student = Student(
        student_id="STU-1042",
        name="Aanya Mehta",
        email="aanya.mehta@example.edu",
        cgpa=8.4,
        backlogs=0,
        skills=frozenset({"Python", "SQL", "Git"}),
    )
    job = Job(
        job_id="JOB-310",
        company_id=company.company_id,
        title="Graduate Software Engineer",
        minimum_cgpa=7.0,
        maximum_backlogs=0,
        required_skills=frozenset({"Python", "SQL"}),
    )
    result = evaluate_eligibility(student, job)

    print("College Placement Management System")
    print(f"Company: {company.name} - {company.location}")
    print(f"Role: {job.title}")
    print(f"Student: {student.name} ({student.student_id})")
    print(f"Decision: {'Eligible' if result.eligible else 'Not eligible'}")
    for reason in result.reasons:
        print(f"- {reason}")


if __name__ == "__main__":
    main()
