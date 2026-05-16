from typing import Annotated

from fastapi import APIRouter, Depends

from app.api.dependencies import DbSession, get_actor_role
from app.domain.rbac import Role
from app.repositories.plugins import PluginRepository
from app.schemas.plugins import PluginRegistrationCreate, PluginRegistrationRead
from app.services.plugins import PluginService

router = APIRouter()


@router.get("", response_model=list[PluginRegistrationRead])
def list_plugins(db: DbSession, actor_role: Annotated[Role, Depends(get_actor_role)]):
    return PluginService(PluginRepository(db)).list_plugins(actor_role)


@router.post("", response_model=PluginRegistrationRead)
def register_plugin(
    payload: PluginRegistrationCreate,
    db: DbSession,
    actor_role: Annotated[Role, Depends(get_actor_role)],
):
    return PluginService(PluginRepository(db)).register_plugin(actor_role, payload)
