# Job Feed API

A Python API for filtering fictional job listings by city, role title, and fresher eligibility.

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn app:app --reload --port 8001
```

Open http://127.0.0.1:8001/docs for interactive API documentation.

## Example endpoints

- GET /jobs
- GET /jobs?city=Pune
- GET /jobs?q=analyst
- GET /jobs?city=Pune&q=analyst
- GET /jobs?fresher_only=false

## Run tests

```bash
python -m pytest -q
```
