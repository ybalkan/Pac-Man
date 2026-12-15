PYTHON := .venv/bin/python
CONFIG ?= config.json

.PHONY: install run

install:
	uv venv --python python3 .venv
	uv pip install --python $(PYTHON) -r requirements.txt

run:
	$(PYTHON) pac-man.py "$(CONFIG)"