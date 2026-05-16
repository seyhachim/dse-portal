from app.domain.rbac import Permission, Role, has_permission


def test_student_can_submit_assignments_and_manage_portfolio():
    assert has_permission(Role.STUDENT, Permission.SUBMIT_ASSIGNMENT)
    assert has_permission(Role.STUDENT, Permission.MANAGE_PORTFOLIO)


def test_student_cannot_grade_or_manage_plugins():
    assert not has_permission(Role.STUDENT, Permission.GRADE_SUBMISSION)
    assert not has_permission(Role.STUDENT, Permission.MANAGE_PLUGINS)


def test_student_contributor_is_limited_to_plugin_development():
    assert has_permission(Role.STUDENT_CONTRIBUTOR, Permission.DEVELOP_PLUGINS)
    assert not has_permission(Role.STUDENT_CONTRIBUTOR, Permission.MANAGE_COURSE)
    assert not has_permission(Role.STUDENT_CONTRIBUTOR, Permission.VIEW_ANALYTICS)


def test_admin_has_all_permissions():
    for permission in Permission:
        assert has_permission(Role.ADMIN, permission)
