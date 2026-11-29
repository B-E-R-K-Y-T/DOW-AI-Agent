import uuid
from typing import Final

import structlog
from celery.result import AsyncResult
from django.contrib.auth.models import AbstractUser
from django.db.models import QuerySet
from django_filters.rest_framework import DjangoFilterBackend
from drf_spectacular.utils import extend_schema
from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.request import Request
from rest_framework.response import Response

from apps.accounts.permissions import checkers
from apps.accounts.permissions.helpers import RoleBasedFilterQuerySetMixin, RoleFilterMatcher
from apps.accounts.permissions.roles import Roles
from apps.ai_workflows.models.config import WorkflowConfig
from apps.ai_workflows.models.mission_scenario import CreateScenarioWorkflow
from apps.ai_workflows.serializers import (
    CreateScenarioWorkflowSerializer,
    ResumeWorkflowSerializer,
    WorkflowAsyncTask,
    WorkflowConfigSerializer,
)
from apps.ai_workflows.tasks.workflow import resume_workflow_by_user_task, start_workflow_by_user_task
from apps.api.filters import WorkflowConfigFilterSet

logger = structlog.get_logger()

TAGS: Final[list[str]] = ['v1 - AI Workflows']


@extend_schema(summary='Работа с ИИ сценариями', tags=TAGS)
class WorkflowConfigModelViewSet(RoleBasedFilterQuerySetMixin, viewsets.ModelViewSet):
    permission_classes = [checkers.IsDefaultUser | checkers.IsSystemAdmin]
    serializer_class = WorkflowConfigSerializer
    queryset = WorkflowConfig.objects.prefetch_related('create_scenarios')
    filter_backends = [DjangoFilterBackend]
    filterset_class = WorkflowConfigFilterSet
    role_filter = RoleFilterMatcher()

    @role_filter.of(Roles.DEFAULT_USER)
    def filter_default_user(self, queryset: QuerySet[WorkflowConfig], user: AbstractUser):
        return queryset.filter(owner=user)

    @extend_schema(
        summary='Запустить ИИ сценарий',
        request=None,
        responses={status.HTTP_201_CREATED: WorkflowAsyncTask},
    )
    @action(detail=True, methods=['post'])
    def schedule(self, request: Request, pk=None):
        instance = self.get_object()
        thread_id = uuid.uuid4()
        async_result: AsyncResult = start_workflow_by_user_task.delay(instance.type, request.user.pk, thread_id)
        serializer = WorkflowAsyncTask({'id': async_result.id, 'state': async_result.state, 'thread_id': thread_id})

        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @extend_schema(
        summary='Перезапустить ИИ сценарий',
        request=ResumeWorkflowSerializer,
        responses={status.HTTP_201_CREATED: WorkflowAsyncTask},
    )
    @action(detail=True, methods=['post'])
    def resume(self, request: Request, pk=None):
        instance = self.get_object()
        serializer_in = ResumeWorkflowSerializer(data=request.data)
        serializer_in.is_valid(raise_exception=True)
        thread_id = serializer_in.validated_data['thread_id']
        answer = serializer_in.validated_data['answer']
        async_result: AsyncResult = resume_workflow_by_user_task.delay(instance.type, answer, thread_id)
        serializer = WorkflowAsyncTask({'id': async_result.id, 'state': async_result.state, 'thread_id': thread_id})

        return Response(serializer.data, status=status.HTTP_202_ACCEPTED)


class _GenericWorkflowModelViewSet(RoleBasedFilterQuerySetMixin, viewsets.ModelViewSet):
    permission_classes = [checkers.IsDefaultUser | checkers.IsSystemAdmin]
    role_filter = RoleFilterMatcher()

    @role_filter.of(Roles.DEFAULT_USER)
    def filter_default_user(self, queryset: QuerySet[WorkflowConfig], user: AbstractUser):
        return queryset.filter(config__owner=user)


@extend_schema(summary='Работа со сценариями создания миссий', tags=TAGS)
class CreateScenarioWorkflowModelViewSet(_GenericWorkflowModelViewSet):
    serializer_class = CreateScenarioWorkflowSerializer
    queryset = CreateScenarioWorkflow.objects.select_related('config')
