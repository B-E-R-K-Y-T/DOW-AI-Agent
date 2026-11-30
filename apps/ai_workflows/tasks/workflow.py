import uuid

from celery import shared_task

from apps.ai_workflows.models.config import WorkflowConfig
from apps.ai_workflows.service.workflows.manage import resume_workflow_by_thread_id, start_workflow_by_user


@shared_task
def start_workflow_by_user_task(strategy: WorkflowConfig.WorkflowType, user_id: int, thread_id: uuid.UUID):
    return start_workflow_by_user(strategy, user_id, thread_id)


@shared_task
def resume_workflow_by_thread_id_task(strategy: WorkflowConfig.WorkflowType, answer: str, thread_id: uuid.UUID):
    return resume_workflow_by_thread_id(strategy, answer, thread_id)
