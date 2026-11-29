from collections.abc import Callable
from enum import StrEnum
from typing import ClassVar, Final

from django.db.models import QuerySet

from apps.accounts.permissions.roles import Roles
from apps.accounts.permissions.util import get_user_roles


class ViewSetAction(StrEnum):
    LIST = 'list'
    RETRIEVE = 'retrieve'
    CREATE = 'create'
    UPDATE = 'update'
    PARTIAL_UPDATE = 'partial_update'
    DESTROY = 'destroy'
    METADATA = 'metadata'


READ_ACTIONS: Final[frozenset] = frozenset(
    {
        ViewSetAction.LIST,
        ViewSetAction.RETRIEVE,
    }
)

WRITE_ACTIONS: Final[frozenset] = frozenset(
    {
        ViewSetAction.CREATE,
        ViewSetAction.UPDATE,
        ViewSetAction.PARTIAL_UPDATE,
        ViewSetAction.DESTROY,
    }
)

DETAIL_ACTIONS: Final[frozenset] = frozenset(
    {
        ViewSetAction.RETRIEVE,
        ViewSetAction.UPDATE,
        ViewSetAction.PARTIAL_UPDATE,
        ViewSetAction.DESTROY,
    }
)


class RoleFilterMatcher:
    def __init__(self):
        self.filters: dict[Roles, Callable] = {}

    def of(self, *roles: Roles):
        def dec(func):
            for role in roles:
                self.filters[role] = func

            return func

        return dec


class RoleBasedFilterQuerySetMixin:
    role_filter: ClassVar[RoleFilterMatcher]

    def is_read_action(self) -> bool:
        return self.action in READ_ACTIONS  # type: ignore[attr-defined]

    def is_write_action(self) -> bool:
        return self.action in WRITE_ACTIONS  # type: ignore[attr-defined]

    def is_detail_action(self) -> bool:
        return self.action in DETAIL_ACTIONS  # type: ignore[attr-defined]

    def get_queryset(self):
        queryset: QuerySet = super().get_queryset()  # type: ignore[attr-defined]
        user = self.request.user  # type: ignore[attr-defined]

        if user.is_superuser:
            return queryset.all()

        roles = get_user_roles(user)

        for role, func in self.role_filter.filters.items():
            if role in roles:
                queryset = func(self, queryset, user)

        return queryset
