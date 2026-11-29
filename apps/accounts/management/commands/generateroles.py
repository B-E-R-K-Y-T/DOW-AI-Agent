from django.contrib.auth.models import Group
from django.core.management.base import BaseCommand

from apps.accounts.permissions.roles import Roles


class Command(BaseCommand):
    help = 'Генерация ролей из файла roles.py'

    def handle(self, *args, **options):
        # noinspection PyTypeChecker
        for role in Roles:
            _, status = Group.objects.get_or_create(name=role)

            if status:
                self.stdout.write(self.style.SUCCESS(f'Роль "{role}" была создана успешно!'))
