from pydantic import EmailStr

from app.domain.rbac import Role
from app.schemas.common import ORMModel


class UserCreate(ORMModel):
    email: EmailStr
    full_name: str
    role: Role


class UserRead(UserCreate):
    id: int
