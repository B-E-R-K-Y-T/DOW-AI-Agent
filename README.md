## Локальный запуск (из корня проекта)

```commandline
docker network create dow-ai-network
```

```commandline
docker-compose -f docker/local/docker-compose.yml -p dow-ai up -d --build
```

## Запуск тестов

```bash
python manage.py test apps --settings=config.test_settings --shuffle
```

### Супер юзер по умолчанию (если собирать из [local](docker/local))

логин: `superadmin`
пароль: `superadmin123`
