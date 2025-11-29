install:
	pip install -r requirements.txt

run:
	python run.py "Analyze ROAS drop"

test:
	pytest tests/test_evaluator.py

clean:
	rm -f logs/run_logs.json
	rm -f reports/*.json
	rm -f reports/report.md
