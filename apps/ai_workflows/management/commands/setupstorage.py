from django.conf import settings
from django.core.management.base import BaseCommand
from langgraph.checkpoint.postgres import PostgresSaver


class Command(BaseCommand):
    help = 'Инициализация БД для хранения состояния графа'

    def handle(self, *args, **options):
        with PostgresSaver.from_conn_string(settings.LANGGRAPH_DB_URL) as checkpointer:
            checkpointer.setup()
