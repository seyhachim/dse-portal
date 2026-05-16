from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.dependencies import get_actor_role
from app.domain.analytics import AssignmentMetricInput
from app.domain.rbac import Role
from app.services.analytics import AnalyticsService

router = APIRouter()


@router.post("/assignments")
def assignment_metrics(
    items: list[AssignmentMetricInput],
    actor_role: Annotated[Role, Depends(get_actor_role)],
):
    return AnalyticsService().assignment_metrics(actor_role, items)
