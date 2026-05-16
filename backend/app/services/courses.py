from app.domain.rbac import Permission, Role
from app.models.course import Cohort, Course, Enrollment
from app.repositories.courses import CohortRepository, CourseRepository, EnrollmentRepository
from app.schemas.courses import CohortCreate, CourseCreate, EnrollmentCreate
from app.services.security import require_permission


class CourseService:
    def __init__(
        self,
        cohorts: CohortRepository,
        courses: CourseRepository,
        enrollments: EnrollmentRepository,
    ):
        self.cohorts = cohorts
        self.courses = courses
        self.enrollments = enrollments

    def create_cohort(self, actor_role: Role, payload: CohortCreate) -> Cohort:
        require_permission(actor_role, Permission.MANAGE_COURSE)
        return self.cohorts.add(Cohort(**payload.model_dump()))

    def create_course(self, actor_role: Role, payload: CourseCreate) -> Course:
        require_permission(actor_role, Permission.MANAGE_COURSE)
        return self.courses.add(Course(**payload.model_dump()))

    def enroll_student(self, actor_role: Role, payload: EnrollmentCreate) -> Enrollment:
        require_permission(actor_role, Permission.MANAGE_ENROLLMENT)
        return self.enrollments.add(Enrollment(**payload.model_dump()))

    def list_courses(self) -> list[Course]:
        return self.courses.list()
