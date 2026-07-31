.PHONY: install lint test run clean

install:
	pip install -e . -r requirements-dev.txt

lint:
	ruff check .

test:
	pytest -v

run:
	phantom-core --interval 30s

clean:
	rm -rf build dist *.egg-info .pytest_cache .ruff_cache
