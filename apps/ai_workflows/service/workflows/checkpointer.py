from django.conf import settings
from langgraph.checkpoint.postgres import PostgresSaver


def get_checkpointer():
    return PostgresSaver.from_conn_string(settings.LANGGRAPH_DB_URL)
