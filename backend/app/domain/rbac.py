from enum import StrEnum


class Role(StrEnum):
    STUDENT = "student"
    LECTURER = "lecturer"
    COORDINATOR = "coordinator"
    ADMIN = "admin"
    STUDENT_CONTRIBUTOR = "student_contributor"


class Permission(StrEnum):
    VIEW_COURSE = "course:view"
    MANAGE_COURSE = "course:manage"
    MANAGE_ENROLLMENT = "enrollment:manage"
    CREATE_ASSIGNMENT = "assignment:create"
    SUBMIT_ASSIGNMENT = "assignment:submit"
    GRADE_SUBMISSION = "submission:grade"
    VIEW_ANALYTICS = "analytics:view"
    MANAGE_PORTFOLIO = "portfolio:manage"
    MANAGE_USERS = "users:manage"
    MANAGE_PLUGINS = "plugins:manage"
    DEVELOP_PLUGINS = "plugins:develop"


ROLE_PERMISSIONS: dict[Role, set[Permission]] = {
    Role.STUDENT: {
        Permission.VIEW_COURSE,
        Permission.SUBMIT_ASSIGNMENT,
        Permission.MANAGE_PORTFOLIO,
    },
    Role.LECTURER: {
        Permission.VIEW_COURSE,
        Permission.MANAGE_COURSE,
        Permission.CREATE_ASSIGNMENT,
        Permission.GRADE_SUBMISSION,
        Permission.VIEW_ANALYTICS,
    },
    Role.COORDINATOR: {
        Permission.VIEW_COURSE,
        Permission.MANAGE_COURSE,
        Permission.MANAGE_ENROLLMENT,
        Permission.VIEW_ANALYTICS,
        Permission.MANAGE_USERS,
    },
    Role.ADMIN: set(Permission),
    Role.STUDENT_CONTRIBUTOR: {
        Permission.DEVELOP_PLUGINS,
    },
}


def has_permission(role: Role, permission: Permission) -> bool:
    return permission in ROLE_PERMISSIONS[role]
