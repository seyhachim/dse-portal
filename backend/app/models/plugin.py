from sqlalchemy import Enum, JSON, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import Base
from app.domain.rbac import Role


class PluginRegistration(Base):
    __tablename__ = "plugin_registrations"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True)
    description: Mapped[str] = mapped_column(String(500))
    owner_role: Mapped[Role] = mapped_column(Enum(Role), default=Role.STUDENT_CONTRIBUTOR)
    extension_point: Mapped[str] = mapped_column(String(120))
    required_capabilities: Mapped[list[str]] = mapped_column(JSON, default=list)
    is_enabled: Mapped[bool] = mapped_column(default=False)
