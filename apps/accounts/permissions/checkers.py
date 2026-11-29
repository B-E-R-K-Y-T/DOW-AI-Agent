from rest_framework import permissions

from apps.accounts.permissions.rbac import BaseRoleCheck
from apps.accounts.permissions.roles import Roles


class AllowAnyCreateOnly(BaseRoleCheck):
    allow_methods = ('OPTIONS', 'POST')


class AllowAnyReadOnly(BaseRoleCheck):
    allow_methods = permissions.SAFE_METHODS


class AllowAnyUpdateOnly(BaseRoleCheck):
    allow_methods = ('OPTIONS', 'PUT', 'PATCH')


class AllowAnyDeleteOnly(BaseRoleCheck):
    allow_methods = ('OPTIONS', 'DELETE')


class AllowAnyCRUOnly(BaseRoleCheck):
    allow_methods = ('OPTIONS', 'GET', 'HEAD', 'POST', 'PUT', 'PATCH')


class IsDefaultUser(BaseRoleCheck):
    roles = [Roles.DEFAULT_USER]


class IsSystemAdmin(BaseRoleCheck):
    roles = [Roles.SYSTEM_ADMIN]
