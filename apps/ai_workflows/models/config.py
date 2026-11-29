from typing import ClassVar

from django.conf import settings
from django.db import models
from django.db.models import QuerySet


class WorkflowConfig(models.Model):
    class WorkflowType(models.TextChoices):
        SCENARIO_CREATE = 'sc', 'Создание сюжетных миссий'

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    type = models.CharField(max_length=16, choices=WorkflowType.choices)
    system_prompt = models.TextField()
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='workflows')

    objects: ClassVar[QuerySet['WorkflowConfig']]

    class Meta:
        verbose_name = 'Настройка ИИ сценария'
        verbose_name_plural = 'Настройки ИИ сценариев'
        constraints = [
            models.UniqueConstraint(fields=['type', 'owner'], name='unique_type_per_owner'),
        ]
