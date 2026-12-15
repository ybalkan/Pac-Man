PYTHON := .venv/bin/python
CONFIG ?= config.json

.PHONY: install

install:
	uv venv --python python3 .venv
	uv pip install --python $(PYTHON) -r requirements.txt