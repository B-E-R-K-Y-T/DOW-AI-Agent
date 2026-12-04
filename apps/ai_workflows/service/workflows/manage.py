import uuid

from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser

from apps.ai_workflows.models.config import WorkflowConfig
from apps.ai_workflows.service.workflows.runners import AbstractWorkflowRunner, CreateScenarioRunner

User: type[AbstractUser] = get_user_model()

_strategies: dict[WorkflowConfig.WorkflowType, type[AbstractWorkflowRunner]] = {
    WorkflowConfig.WorkflowType.SCENARIO_CREATE: CreateScenarioRunner,
}


def get_workflow_starter_cls(strategy: WorkflowConfig.WorkflowType) -> type[AbstractWorkflowRunner]:
    starter = _strategies[strategy]

    return starter


def start_workflow_by_user(strategy: WorkflowConfig.WorkflowType, user_id: int, thread_id: uuid.UUID):
    starter_cls = get_workflow_starter_cls(strategy)
    starter = starter_cls(thread_id=thread_id)
    user = User.objects.get(pk=user_id)

    return starter.start(user)


def resume_workflow_by_thread_id(strategy: WorkflowConfig.WorkflowType, answer: str, thread_id: uuid.UUID):
    starter_cls = get_workflow_starter_cls(strategy)
    starter = starter_cls(thread_id=thread_id)

    return starter.resume(answer)
