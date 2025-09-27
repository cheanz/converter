.PHONY: setup run test fmt


setup:
python -m venv .venv && . .venv/bin/activate && \
pip install -U pip && pip install -e . && pip install pytest


run:
. .venv/bin/activate && birdpix convert samples/ --out out/


test:
. .venv/bin/activate && pytest


fmt:
. .venv/bin/activate && python -m pip install black && black birdpix