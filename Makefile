run:
	uvicorn app.main:app --reload --port 9000

test:
	pytest -q
