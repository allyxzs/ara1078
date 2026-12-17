.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1078 demo
grafico:
	./bin/ara1078 grafico assets/grafico.svg
serve:
	./bin/ara1078 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1078 grafico /tmp/ara1078-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1078-grafico-check.svg
	./bin/ara1078 demo > /dev/null
	./bin/ara1078 assess exemplo/pontes.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
