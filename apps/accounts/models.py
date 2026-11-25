from typing import ClassVar

from django.contrib.auth.models import AbstractUser
from django.db import models
from django.db.models import QuerySet


class User(AbstractUser):
    department = models.CharField(max_length=255, blank=True)
    company = models.CharField(max_length=255, blank=True)
    full_name = models.CharField(max_length=150, blank=True)
    title = models.CharField(max_length=64, blank=True)

    objects: ClassVar[QuerySet['User']]
