.PHONY: build test demo grafico serve assets check clean

build:
	./bin/ara102 --version

test:
	python3 -m unittest discover -s tests -v

demo:
	./bin/ara102 demo

grafico:
	./bin/ara102 grafico assets/grafico.svg

serve:
	./bin/ara102 serve

assets:
	python3 tools/make_assets.py

check: test
	./bin/ara102 grafico /tmp/ara102-grafico-check.svg
	diff assets/grafico.svg /tmp/ara102-grafico-check.svg
	./bin/ara102 demo > /dev/null
	./bin/ara102 executar exemplo/algoritmo.json > /dev/null

clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
