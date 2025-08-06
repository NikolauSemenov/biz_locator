.EXPORT_ALL_VARIABLES:
PROJECT_NAME ?= biz_locator
SERVICE_NAME ?= app

export PYTHONPATH := $(shell pwd):$(PYTHONPATH)

build:
	docker-compose -p $(PROJECT_NAME) build

migration:
	docker-compose -p $(PROJECT_NAME) run --rm -e POSTGRES_DBNAME=orgdb $(SERVICE_NAME) \
		poetry run alembic -c /app/alembic.ini upgrade head

downgrade_last_revision:
	docker-compose -p $(PROJECT_NAME) run --rm -e POSTGRES_DBNAME=orgdb $(SERVICE_NAME) \
		poetry run alembic downgrade -1

revision:
	docker-compose -p $(PROJECT_NAME) run --rm --no-deps $(SERVICE_NAME) \
		poetry run alembic revision --autogenerate -m "$(MESSAGE)"

test:
	docker-compose -p $(PROJECT_NAME) run --rm -e POSTGRES_DBNAME=test $(SERVICE_NAME) \
		pytest --cov=apps --tb=native -p no:warnings -v tests/$(DIRR)

up:
	docker-compose -p $(PROJECT_NAME) up -d

stop:
	docker-compose -p $(PROJECT_NAME) stop $(SERVICE_NAME)

down:
	docker-compose -p $(PROJECT_NAME) down

logging:
	docker-compose -p $(PROJECT_NAME) logs -f --tail="50" $(SERVICE_NAME)

ps:
	docker-compose -p $(PROJECT_NAME) ps

restart:
	docker-compose -p $(PROJECT_NAME) restart $(SERVICE_NAME)

test_data_db:
	docker-compose -p $(PROJECT_NAME) run --rm populate
