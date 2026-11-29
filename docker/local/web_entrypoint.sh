#!/bin/bash

# Выполнить миграции
python manage.py migrate
echo "MIGRATIONS COMPLETED WITH EXIT CODE: $?"

# Создать суперпользователя если не существует
python manage.py shell << EOF
from django.contrib.auth import get_user_model;
User = get_user_model();
if not User.objects.filter(username='superadmin').exists():
    print('Superuser creating...')
    User.objects.create_superuser('superadmin', 'admin@example.com', 'superadmin123')
    print('Superuser created')
EOF

python manage.py generateroles
python manage.py setupstorage

# Запустить команду из CMD
exec "$@"
