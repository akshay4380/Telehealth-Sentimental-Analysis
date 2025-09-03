# Simple convenience targets
.PHONY: data charts

data:
	python scripts/generate_synthetic_data.py

charts:
	python scripts/run_analysis.py
