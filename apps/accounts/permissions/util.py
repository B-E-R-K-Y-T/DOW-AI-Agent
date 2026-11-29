from django.contrib.auth.models import AbstractUser

from apps.accounts.permissions.roles import Roles


def get_user_roles(user: AbstractUser) -> frozenset[str]:
    if not hasattr(user, '_cached_roles'):
        user._cached_roles = frozenset(user.groups.values_list('name', flat=True))

    return user._cached_roles


def has_any_role(user: AbstractUser, roles: list[Roles]) -> bool:
    return not get_user_roles(user).isdisjoint(roles)
