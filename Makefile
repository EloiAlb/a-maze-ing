install:
	uv venv .venv
	uv pip install -r requirements.txt

run:
	.venv/bin/python a_maze_ing.py config.txt

debug:
	.venv/bin/python -m pdb a_maze_ing.py config.txt

clean:
	rm -rf __pycache__ */__pycache__ .mypy_cache

lint:
	.venv/bin/flake8 .
	.venv/bin/mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

.PHONY: install run debug clean lint
