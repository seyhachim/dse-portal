from app.domain.rbac import Permission, Role
from app.models.plugin import PluginRegistration
from app.repositories.plugins import PluginRepository
from app.schemas.plugins import PluginRegistrationCreate
from app.services.security import require_permission


class PluginService:
    def __init__(self, plugins: PluginRepository):
        self.plugins = plugins

    def register_plugin(
        self,
        actor_role: Role,
        payload: PluginRegistrationCreate,
    ) -> PluginRegistration:
        require_permission(actor_role, Permission.DEVELOP_PLUGINS)
        return self.plugins.add(PluginRegistration(**payload.model_dump()))

    def list_plugins(self, actor_role: Role) -> list[PluginRegistration]:
        require_permission(actor_role, Permission.MANAGE_PLUGINS)
        return self.plugins.list()
