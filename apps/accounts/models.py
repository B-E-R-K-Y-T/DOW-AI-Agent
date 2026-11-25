from typing import ClassVar

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import QuerySet


class User(AbstractUser):
    objects: ClassVar[QuerySet['User']]
