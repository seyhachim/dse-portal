from datetime import datetime

from app.schemas.common import ORMModel


class AssignmentCreate(ORMModel):
    course_id: int
    title: str
    description: str = ""
    due_at: datetime | None = None
    max_score: float = 100


class AssignmentRead(AssignmentCreate):
    id: int


class SubmissionCreate(ORMModel):
    assignment_id: int
    student_id: int
    artifact_url: str


class SubmissionGrade(ORMModel):
    score: float
    feedback: str | None = None
