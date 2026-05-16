from app.schemas.common import ORMModel


class CohortCreate(ORMModel):
    name: str
    academic_year: str


class CohortRead(CohortCreate):
    id: int


class CourseCreate(ORMModel):
    code: str
    title: str
    cohort_id: int
    lecturer_id: int | None = None


class CourseRead(CourseCreate):
    id: int


class EnrollmentCreate(ORMModel):
    student_id: int
    course_id: int
