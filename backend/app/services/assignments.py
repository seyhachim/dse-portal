from app.domain.rbac import Permission, Role
from app.models.assignment import Assignment, Submission
from app.repositories.assignments import AssignmentRepository, SubmissionRepository
from app.schemas.assignments import AssignmentCreate, SubmissionCreate, SubmissionGrade
from app.services.security import require_permission


class AssignmentService:
    def __init__(self, assignments: AssignmentRepository, submissions: SubmissionRepository):
        self.assignments = assignments
        self.submissions = submissions

    def create_assignment(self, actor_role: Role, payload: AssignmentCreate) -> Assignment:
        require_permission(actor_role, Permission.CREATE_ASSIGNMENT)
        return self.assignments.add(Assignment(**payload.model_dump()))

    def submit_assignment(self, actor_role: Role, payload: SubmissionCreate) -> Submission:
        require_permission(actor_role, Permission.SUBMIT_ASSIGNMENT)
        return self.submissions.add(Submission(**payload.model_dump()))

    def grade_submission(
        self,
        actor_role: Role,
        submission_id: int,
        payload: SubmissionGrade,
    ) -> Submission:
        require_permission(actor_role, Permission.GRADE_SUBMISSION)
        submission = self.submissions.get(submission_id)
        if submission is None:
            raise ValueError("Submission not found")
        submission.score = payload.score
        submission.feedback = payload.feedback
        self.submissions.db.commit()
        self.submissions.db.refresh(submission)
        return submission
