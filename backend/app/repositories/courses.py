from app.models.course import Cohort, Course, Enrollment
from app.repositories.base import Repository


class CohortRepository(Repository[Cohort]):
    model = Cohort


class CourseRepository(Repository[Course]):
    model = Course


class EnrollmentRepository(Repository[Enrollment]):
    model = Enrollment
