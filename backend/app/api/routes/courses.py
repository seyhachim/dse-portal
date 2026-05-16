from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.dependencies import DbSession, get_actor_role
from app.domain.rbac import Role
from app.repositories.courses import CohortRepository, CourseRepository, EnrollmentRepository
from app.schemas.courses import CohortCreate, CohortRead, CourseCreate, CourseRead, EnrollmentCreate
from app.services.courses import CourseService

router = APIRouter()


def _service(db: DbSession) -> CourseService:
    return CourseService(CohortRepository(db), CourseRepository(db), EnrollmentRepository(db))


@router.get("", response_model=list[CourseRead])
def list_courses(db: DbSession):
    return _service(db).list_courses()


@router.post("/cohorts", response_model=CohortRead)
def create_cohort(
    payload: CohortCreate,
    db: DbSession,
    actor_role: Annotated[Role, Depends(get_actor_role)],
):
    return _service(db).create_cohort(actor_role, payload)


@router.post("", response_model=CourseRead)
def create_course(
    payload: CourseCreate,
    db: DbSession,
    actor_role: Annotated[Role, Depends(get_actor_role)],
):
    return _service(db).create_course(actor_role, payload)


@router.post("/enrollments")
def enroll_student(
    payload: EnrollmentCreate,
    db: DbSession,
    actor_role: Annotated[Role, Depends(get_actor_role)],
):
    enrollment = _service(db).enroll_student(actor_role, payload)
    return {"id": enrollment.id, "student_id": enrollment.student_id, "course_id": enrollment.course_id}
