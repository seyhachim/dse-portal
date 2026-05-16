from app.domain.analytics import AssignmentMetric, AssignmentMetricInput, calculate_assignment_metrics
from app.domain.rbac import Permission, Role
from app.services.security import require_permission


class AnalyticsService:
    def assignment_metrics(
        self,
        actor_role: Role,
        items: list[AssignmentMetricInput],
    ) -> list[AssignmentMetric]:
        require_permission(actor_role, Permission.VIEW_ANALYTICS)
        return calculate_assignment_metrics(items)
