from typing import Final

from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema
from rest_framework import permissions, viewsets

from apps.accounts.serializers import UserSerializer
from apps.api.filters import UserIsActiveFieldFilter

TAGS: Final[list[str]] = ['v1 - Users']

User: AbstractUser = get_user_model()


@extend_schema(
    summary='Получить список пользователей',
    tags=TAGS,
)
class UserReadOnlyModelViewSet(viewsets.ReadOnlyModelViewSet):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = UserSerializer
    queryset = User.objects.all()
    filter_backends = [DjangoFilterBackend]
    filterset_class = UserIsActiveFieldFilter
