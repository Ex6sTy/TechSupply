# TechSupply

Django + DRF проект: платформа торговой сети электроники.

## Стек
Windows, Python 3.11, Poetry, Django 5.x, DRF 3.14, PostgreSQL 10+, django-filter.

## Установка
```bash
poetry install
```

### Создайте .env в корне:
```bash
POSTGRES_DB=techsupply_db
POSTGRES_USER=techsupply_user
POSTGRES_PASSWORD=techsupply_pass
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
DJANGO_DEBUG=True
DJANGO_SECRET_KEY=django-insecure-u7d9_9%5@a!2y!3w1yq0m5s&k3#6d4z
```

### Миграции и запуск
```bash
poetry run python manage.py migrate
poetry run python manage.py createsuperuser
poetry run python manage.py runserver
```

## Админка

/admin/ — фильтр по городу, ссылка на поставщика, action «Очистить задолженность».

## API

Браузируемый API: /api/
CRUD узлов: GET/POST /api/nodes/, GET/PUT/PATCH/DELETE /api/nodes/{id}/
Фильтр по стране: ?country=Russia
Доступ: только активные сотрудники (is_active=True, is_staff=True) через /api-auth/login/.

## Проверка

Зайти в /api-auth/login/.

Открыть /api/nodes/.

Создать узел без поля debt_to_supplier (запрещено в API).
