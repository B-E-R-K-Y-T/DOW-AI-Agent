"""
Тут можно мокнуть настройки для прогона тестов
"""

from .settings import *

INSTALLED_APPS.remove('easyaudit')  # noqa: F405

DB_ENGINE = 'django.db.backends.sqlite3'
DB_NAME = ':memory:'

DATABASES = {
    'default': {
        'ENGINE': DB_ENGINE,
        'NAME': DB_NAME,
        'USER': '',
        'PASSWORD': '',
        'HOST': '',
        'PORT': '',
    }
}

CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.locmem.LocMemCache',
        'LOCATION': 'unique-snowflake',
    }
}
