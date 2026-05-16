from app.models.portfolio import PortfolioProject
from app.repositories.base import Repository


class PortfolioRepository(Repository[PortfolioProject]):
    model = PortfolioProject
