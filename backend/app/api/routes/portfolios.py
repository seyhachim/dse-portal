from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.dependencies import DbSession, get_actor_role
from app.domain.rbac import Role
from app.repositories.portfolios import PortfolioRepository
from app.schemas.portfolios import PortfolioProjectCreate, PortfolioProjectRead
from app.services.portfolios import PortfolioService

router = APIRouter()


@router.post("/projects", response_model=PortfolioProjectRead)
def create_project(
    payload: PortfolioProjectCreate,
    db: DbSession,
    actor_role: Annotated[Role, Depends(get_actor_role)],
):
    return PortfolioService(PortfolioRepository(db)).create_project(actor_role, payload)
