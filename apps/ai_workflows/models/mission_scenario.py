from typing import ClassVar

from django.db import models
from django.db.models import QuerySet


class CreateScenarioWorkflow(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    config = models.ForeignKey('ai_workflows.WorkflowConfig', on_delete=models.CASCADE, related_name='create_scenarios')
    scenario = models.TextField(default='', blank=True, null=True)
    gameplay = models.TextField(default='', blank=True, null=True)
    intro = models.TextField(default='', blank=True, null=True)
    outro = models.TextField(default='', blank=True, null=True)

    objects: ClassVar[QuerySet['CreateScenarioWorkflow']]

    class Meta:
        verbose_name = 'ИИ сценарий создания миссии'
        verbose_name_plural = 'ИИ сценарии создания миссии'


class Marker(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    name = models.CharField(max_length=255)
    description = models.TextField()
    is_trigger = models.BooleanField(default=False)
    workflow = models.ForeignKey(
        'ai_workflows.CreateScenarioWorkflow', on_delete=models.CASCADE, related_name='markers'
    )

    objects: ClassVar[QuerySet['Marker']]

    class Meta:
        verbose_name = 'Маркер'
        verbose_name_plural = 'Маркеры'


class LuaFunction(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    name = models.CharField(max_length=64)
    description = models.TextField()
    code = models.TextField()
    workflow = models.ForeignKey(
        'ai_workflows.CreateScenarioWorkflow', on_delete=models.CASCADE, related_name='lua_functions'
    )

    objects: ClassVar[QuerySet['LuaFunction']]

    class Meta:
        verbose_name = 'Lua Функция'
        verbose_name_plural = 'Lua Функции'
