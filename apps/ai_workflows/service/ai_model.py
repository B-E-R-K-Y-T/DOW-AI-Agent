from django.conf import settings
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model=settings.MAIN_MODEL_NAME,
    base_url=settings.MAIN_MODEL_BASE_URL,
    temperature=settings.MAIN_MODEL_TEMPERATURE,
)
