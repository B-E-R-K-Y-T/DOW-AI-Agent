from django.contrib import admin

from apps.ai_workflows.models.config import WorkflowConfig


@admin.register(WorkflowConfig)
class WorkflowAdmin(admin.ModelAdmin):
    list_display = ('id', 'type', 'owner')
