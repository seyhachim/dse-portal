from app.domain.rbac import Role
from app.schemas.common import ORMModel


class PluginRegistrationCreate(ORMModel):
    name: str
    description: str
    owner_role: Role = Role.STUDENT_CONTRIBUTOR
    extension_point: str
    required_capabilities: list[str] = []


class PluginRegistrationRead(PluginRegistrationCreate):
    id: int
    is_enabled: bool
