deps-install:
	pip install -r requirements.txt

venv-run:
	source .venv/bin/activate

run-migrations:
	alembic upgrade head

run:
	uvicorn to_do_fastapi.main:app --reload

test:
	pytest

ruff:
	ruff check .

ruff-fix:
	ruff check . --fix

format:
	ruff format .

freeze:
	pip freeze > requirements.txt

up:
	docker-compose up -d
