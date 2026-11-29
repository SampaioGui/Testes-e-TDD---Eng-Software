.PHONY: test docs serve-docs

test:
	python3 -m unittest discover -v

docs:
	./scripts/gerar_docs.sh

serve-docs:
	python3 -m pydoc -b
