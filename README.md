# job-feed-starter (practice repo for a hiring task)

# job-feed-starter

A small Python job feed with a fresher-only search API. The sample data contains fictional posts.

## Run locally

Requires Python 3.10 or newer. No runtime packages are required.

```powershell
python -m jobfeed.api
```

The API listens on port 8000 by default (override with `PORT`). Try `http://localhost:8000/jobs`, or filter it with `http://localhost:8000/jobs?city=Pune&q=analyst`. Responses are JSON, filtered to fresher-friendly roles, and sorted newest first.

## Tests

Install pytest and run the suite:

```powershell
python -m pip install pytest
python -m pytest -q
```

## Container deployment

Build and run the included container with `docker build -t job-feed .` and `docker run --rm -p 8000:8000 job-feed`. For a public deployment, use a Python-capable host that supports Docker, expose port 8000, and configure its health check to request `/jobs`. This repository has not been deployed; a hosting account and deployment target are still needed.
