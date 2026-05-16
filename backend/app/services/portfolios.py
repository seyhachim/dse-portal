from app.domain.rbac import Permission, Role
from app.models.portfolio import PortfolioProject
from app.repositories.portfolios import PortfolioRepository
from app.schemas.portfolios import PortfolioProjectCreate
from app.services.security import require_permission


class PortfolioService:
    def __init__(self, portfolios: PortfolioRepository):
        self.portfolios = portfolios

    def create_project(self, actor_role: Role, payload: PortfolioProjectCreate) -> PortfolioProject:
        require_permission(actor_role, Permission.MANAGE_PORTFOLIO)
        return self.portfolios.add(PortfolioProject(**payload.model_dump()))
