PYTHON := .venv/bin/python
CONFIG ?= config.json

.PHONY: install run debug

install:
	uv venv --python python3 .venv
	uv pip install --python $(PYTHON) -r requirements.txt

run:
	$(PYTHON) pac-man.py "$(CONFIG)"

debug:
	$(PYTHON) -m pdb pac-man.py "$(CONFIG)"

