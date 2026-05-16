from fastapi import HTTPException, status

from app.domain.rbac import Permission, Role, has_permission


def require_permission(role: Role, permission: Permission) -> None:
    if not has_permission(role, permission):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"{role.value} cannot perform {permission.value}",
        )
