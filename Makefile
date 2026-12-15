VENV := $(or $(PACMAN_VENV),.venv)
PYTHON := $(VENV)/bin/python
CONFIG ?= config.json

.PHONY: install run debug clean lint lint-strict

install:
	mkdir -p "$(dir $(VENV))"
	test -x "$(PYTHON)" || uv venv --python python3 "$(VENV)"
	uv pip install --python "$(PYTHON)" -r requirements.txt

run:
	"$(PYTHON)" pac-man.py "$(CONFIG)"

debug:
	"$(PYTHON)" -m pdb pac-man.py "$(CONFIG)"

clean:
	find . -path './.venv' -prune -o -type d -name '__pycache__' -exec rm -rf {} +
	find . -path './.venv' -prune -o -type f -name '*.pyc' -exec rm -f {} +
	rm -rf .mypy_cache .pytest_cache .ruff_cache

lint:
	"$(PYTHON)" -m flake8 .
	"$(PYTHON)" -m mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

lint-strict:
	"$(PYTHON)" -m flake8 .
	"$(PYTHON)" -m mypy . --strict