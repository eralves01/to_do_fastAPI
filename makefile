deps-install:
	pip install -r requirements.txt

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
