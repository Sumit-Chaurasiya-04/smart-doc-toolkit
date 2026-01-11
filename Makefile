setup:
	pip install -r requirements.txt

run:
	streamlit run app/main.py

test:
	pytest

lint:
	flake8 app/

data:
	python scripts/generate_samples.py