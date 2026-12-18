.PHONY: build test demo grafico serve assets check clean
build:
	./bin/ara1626 --version
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1626 demo
grafico:
	./bin/ara1626 grafico assets/grafico.svg
serve:
	./bin/ara1626 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1626 grafico /tmp/ara1626-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1626-grafico-check.svg
	./bin/ara1626 demo > /dev/null
	./bin/ara1626 review exemplo/exemplo.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
