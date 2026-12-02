from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser

from apps.ai_workflows.models.config import WorkflowConfig

User: AbstractUser = get_user_model()


def get_workflow_config_for_user(config_type: WorkflowConfig.WorkflowType, owner_id: int) -> WorkflowConfig:
    return WorkflowConfig.objects.get(type=config_type, owner=User.objects.get(pk=owner_id))
