from typing import Annotated

from fastapi import Depends, Header
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.domain.rbac import Role

DbSession = Annotated[Session, Depends(get_db)]


def get_actor_role(x_actor_role: Annotated[str | None, Header()] = None) -> Role:
    if x_actor_role is None:
        return Role.ADMIN
    return Role(x_actor_role)
