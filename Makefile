.PHONY: install format lint run

install:
	pip install -r requirements.txt

format:
	black .
	isort .

lint:
	flake8 src

run:
	python -m src.extraction.main
transform:
	python -m src.transformation.main
precommit:
	pre-commit run --all-files || true