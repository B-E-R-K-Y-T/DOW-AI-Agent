from enum import StrEnum, auto

import structlog
from django.contrib.auth import get_user_model
from django.contrib.auth.models import AbstractUser
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import ChatPromptTemplate
from langgraph.types import interrupt

from apps.ai_workflows.models.config import WorkflowConfig
from apps.ai_workflows.models.mission_scenario import CreateScenarioWorkflow
from apps.ai_workflows.service.ai_model import llm
from apps.ai_workflows.service.workflows.scenario_create.schemas import AgentState
from apps.ai_workflows.service.workflows.util import get_workflow_config_for_user

logger = structlog.get_logger()


class Nodes(StrEnum):
    GENERATE_MARKERS = auto()


User: AbstractUser = get_user_model()


def generate_markers(state: AgentState):
    user_id = state['owner_id']

    scenario = interrupt('Уточните пожалуйста сюжет карты')
    logger.info('Received scenario from user', extra={'user_id': user_id})
    gameplay = interrupt('Уточните пожалуйста геймплей карты')
    logger.info('Received gameplay from user', extra={'user_id': user_id})
    intro = interrupt('Уточните пожалуйста сюжет вступительного ролика карты')
    logger.info('Received intro from user', extra={'user_id': user_id})
    outro = interrupt('Уточните пожалуйста сюжет финального ролика карты')
    logger.info('Received outro from user', extra={'user_id': user_id})

    config = get_workflow_config_for_user(WorkflowConfig.WorkflowType.SCENARIO_CREATE, user_id)

    prompt_template = ChatPromptTemplate.from_messages(
        [
            SystemMessage(content=config.system_prompt),
            HumanMessage(
                content='Держи описание сюжета карты от пользователя: "{scenario}".\n'
                'Тебе все понятно? ОПИСАНИЕ ИСЧЕРПЫВАЮЩЕЕ И ОСМЫСЛЕННОЕ В РАМКАХ Warhammer 40.000?\n'
                'Если нужны дополнительные детали - напиши!\n'
            ),
        ]
    )
    chain = prompt_template | llm
    response = chain.invoke({'scenario': scenario})

    logger.debug('AI responded', extra={'ai_response': response.content})

    scenario_obj: CreateScenarioWorkflow = CreateScenarioWorkflow.objects.create(
        config=config,
        scenario=scenario,
        gameplay=gameplay,
        intro=intro,
        outro=outro,
    )

    return {'scenario_obj_id': scenario_obj.pk}
