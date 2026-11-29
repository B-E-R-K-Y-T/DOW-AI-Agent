from enum import StrEnum, auto

import structlog
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from langchain_core.messages import SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langgraph.types import interrupt

from apps.ai_workflows.models.config import WorkflowConfig
from apps.ai_workflows.models.mission_scenario import CreateScenarioWorkflow
from apps.ai_workflows.service.ai_model import llm
from apps.ai_workflows.service.workflows.scenario_create.schemas import AgentState
from apps.ai_workflows.service.workflows.util import get_workflow_config

logger = structlog.get_logger()


class Nodes(StrEnum):
    TEST = auto()


User: AbstractUser = get_user_model()


def ai_hello(state: AgentState):
    logger.info(state)
    config = get_workflow_config(WorkflowConfig.WorkflowType.SCENARIO_CREATE, state['owner_id'])

    logger.info('ai_hello')
    logger.info(state['thread_id'])
    prompt_template = ChatPromptTemplate.from_messages(
        [
            SystemMessage(content=config.system_prompt),
            (
                'human',
                'Держи описание сюжета карты от пользователя: "{text}".\n'
                'Тебе все понятно? ОПИСАНИЕ ИСЧЕРПЫВАЮЩЕЕ И ОСМЫСЛЕННОЕ В РАМКАХ Warhammer 40.000?\n'
                'Если нужны дополнительные детали - напиши!\n',
            ),
        ]
    )
    chain = prompt_template | llm
    response = chain.invoke(
        {
            'text': 'Hello world!',
        }
    )

    logger.info(response.content)

    CreateScenarioWorkflow.objects.create(config=config)
    answer = interrupt('Уточните пожалуйста еще немного деталей ролика')
    logger.info(answer)

    return {}
