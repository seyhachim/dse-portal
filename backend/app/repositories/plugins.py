from app.models.plugin import PluginRegistration
from app.repositories.base import Repository


class PluginRepository(Repository[PluginRegistration]):
    model = PluginRegistration
