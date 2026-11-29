from typing import ClassVar

from rest_framework import permissions

from apps.accounts.permissions.roles import Roles
from apps.accounts.permissions.util import has_any_role


class BaseRoleCheck(permissions.IsAuthenticated):
    roles: ClassVar[list[Roles] | None] = None
    allow_methods: ClassVar[tuple[str] | None] = None

    def has_permission(self, request, view):
        if not super().has_permission(request, view):
            return False

        if request.user.is_superuser:
            return True

        if self.roles is not None and not has_any_role(request.user, self.roles):
            return False

        if self.allow_methods is None:
            return True

        return request.method in self.allow_methods


def create_roles_checker(valid_roles: list[Roles], valid_methods: tuple[str] | None = None) -> type[BaseRoleCheck]:
    class _GenericBaseRoleCheck(BaseRoleCheck):
        roles = valid_roles
        allow_methods = valid_methods

    return _GenericBaseRoleCheck
