from app.schemas.common import ORMModel


class PortfolioProjectCreate(ORMModel):
    student_id: int
    title: str
    summary: str
    artifact_url: str
    is_public: bool = False


class PortfolioProjectRead(PortfolioProjectCreate):
    id: int
