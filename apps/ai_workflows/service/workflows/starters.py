import uuid
from abc import ABC, abstractmethod
from enum import StrEnum, auto

import structlog
from django.contrib.auth.models import AbstractUser
from langgraph.types import Command, Interrupt

from apps.ai_workflows.service.workflows.checkpointer import get_checkpointer
from apps.ai_workflows.service.workflows.scenario_create.graph import create_scenario_workflow

logger = structlog.get_logger()


class Status(StrEnum):
    COMPLETED = auto()
    INTERRUPT = auto()


class AbstractWorkflowStarter(ABC):
    def __init__(self, thread_id: uuid.UUID):
        self.thread_id = str(thread_id)

    @abstractmethod
    def start(self, user: AbstractUser): ...

    @abstractmethod
    def resume(self, answer: str): ...

    def convert_interrupt_to_dict(self, interrupt: Interrupt):
        return {
            'status': Status.INTERRUPT,
            'question': interrupt.value,
            'thread_id': self.thread_id,
        }

    def build_result(self, result):
        if '__interrupt__' in result:
            return self.convert_interrupt_to_dict(result['__interrupt__'][0])

        return {
            'status': Status.COMPLETED,
            'data': result,
            'thread_id': self.thread_id,
        }


class CreateScenarioStarter(AbstractWorkflowStarter):
    def start(self, user: AbstractUser):
        logger.info(f'start: {self.thread_id}')
        config = {'configurable': {'thread_id': self.thread_id}}

        with get_checkpointer() as checkpointer:
            graph = create_scenario_workflow.compile(checkpointer=checkpointer)
            result = graph.invoke({'owner_id': user.pk, 'thread_id': self.thread_id}, config=config)

        return self.build_result(result)

    def resume(self, answer: str):
        logger.info(f'resume: {self.thread_id}')
        config = {'configurable': {'thread_id': self.thread_id}}

        with get_checkpointer() as checkpointer:
            graph = create_scenario_workflow.compile(checkpointer=checkpointer)
            result = graph.invoke(Command(resume=answer), config=config)

        return self.build_result(result)
