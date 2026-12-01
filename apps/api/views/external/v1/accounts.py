from typing import Final

from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from drf_spectacular.utils import extend_schema
from rest_framework import generics, permissions

from apps.accounts.serializers import UserSerializer

TAGS: Final[list[str]] = ['v1 - Users']

User: type[AbstractUser] = get_user_model()


@extend_schema(summary='Получить данные о себе', tags=TAGS)
class UserRetrieveAPIView(generics.RetrieveAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user
