from typing import ClassVar

from django.contrib.auth.models import AbstractUser
from django.db.models import QuerySet


class User(AbstractUser):
    objects: ClassVar[QuerySet['User']]
