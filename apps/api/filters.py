from django_filters import ChoiceFilter
from django_filters.rest_framework import FilterSet

from apps.ai_workflows.models.config import WorkflowConfig


class WorkflowConfigFilterSet(FilterSet):
    type = ChoiceFilter(choices=WorkflowConfig.WorkflowType.choices)

    class Meta:
        model = WorkflowConfig
        fields = [
            'type',
        ]
