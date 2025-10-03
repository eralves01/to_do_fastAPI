VENV := .venv
PYTHON := python3
PIP := pip

.PHONY: venv install

venv-install:
	sudo apt install python3.12-venv -y

drop-venv:
	rm -rf .venv

venv:
	$(PYTHON) -m venv $(VENV)

open-venv:
	. $(VENV)/bin/activate

install-libs:
	sudo apt update && \
	pip install pytest

install:
	pip install --upgrade pip && pip install -r requirements.txt

init-install: drop-venv venv open-venv install install-libs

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
