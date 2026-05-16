from app.models.assignment import Assignment, Submission
from app.repositories.base import Repository


class AssignmentRepository(Repository[Assignment]):
    model = Assignment


class SubmissionRepository(Repository[Submission]):
    model = Submission
