from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from app.api.dependencies import DbSession, get_actor_role
from app.domain.rbac import Role
from app.repositories.assignments import AssignmentRepository, SubmissionRepository
from app.schemas.assignments import AssignmentCreate, AssignmentRead, SubmissionCreate, SubmissionGrade
from app.services.assignments import AssignmentService

router = APIRouter()


def _service(db: DbSession) -> AssignmentService:
    return AssignmentService(AssignmentRepository(db), SubmissionRepository(db))


@router.post("", response_model=AssignmentRead)
def create_assignment(
    payload: AssignmentCreate,
    db: DbSession,
    actor_role: Annotated[Role, Depends(get_actor_role)],
):
    return _service(db).create_assignment(actor_role, payload)


@router.post("/submissions")
def submit_assignment(
    payload: SubmissionCreate,
    db: DbSession,
    actor_role: Annotated[Role, Depends(get_actor_role)],
):
    submission = _service(db).submit_assignment(actor_role, payload)
    return {"id": submission.id, "assignment_id": submission.assignment_id}


@router.post("/submissions/{submission_id}/grade")
def grade_submission(
    submission_id: int,
    payload: SubmissionGrade,
    db: DbSession,
    actor_role: Annotated[Role, Depends(get_actor_role)],
):
    try:
        submission = _service(db).grade_submission(actor_role, submission_id, payload)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc)) from exc
    return {"id": submission.id, "score": submission.score, "feedback": submission.feedback}
