from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from rest_framework import serializers
from rest_framework.validators import UniqueTogetherValidator

from apps.accounts.serializers import UserSerializer
from apps.ai_workflows.models.config import WorkflowConfig
from apps.ai_workflows.models.mission_scenario import CreateScenarioWorkflow

User: AbstractUser = get_user_model()


class WorkflowAsyncTask(serializers.Serializer):
    id = serializers.UUIDField()
    state = serializers.CharField()
    thread_id = serializers.UUIDField()


class ResumeWorkflowSerializer(serializers.Serializer):
    thread_id = serializers.UUIDField()
    answer = serializers.CharField()


class CreateScenarioWorkflowSerializer(serializers.ModelSerializer):
    config_id = serializers.PrimaryKeyRelatedField(source='config', queryset=WorkflowConfig.objects.all())

    class Meta:
        model = CreateScenarioWorkflow
        fields = [
            'id',
            'created_at',
            'updated_at',
            'config_id',
        ]


class WorkflowConfigSerializer(serializers.ModelSerializer):
    owner = serializers.HiddenField(default=serializers.CurrentUserDefault())
    owner_detail = UserSerializer(source='owner', read_only=True)
    create_scenarios = CreateScenarioWorkflowSerializer(read_only=True, many=True)

    class Meta:
        model = WorkflowConfig
        fields = [
            'id',
            'created_at',
            'updated_at',
            'type',
            'system_prompt',
            'owner',
            'owner_detail',
            'create_scenarios',
        ]
        validators = [
            UniqueTogetherValidator(
                queryset=WorkflowConfig.objects.all(),
                fields=('type', 'owner'),
                message='ИИ сценарий с таким type уже существует у этого пользователя.',
            )
        ]
