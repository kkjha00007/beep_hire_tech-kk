# job-feed-starter

A small Python job feed with a fresher-only search API. The sample data contains fictional posts.

## Run locally

Requires Python 3.10 or newer. No runtime packages are required.

```bash
python -m jobfeed.api
```

The API listens on port 8000 by default (override with `PORT`). Try `http://localhost:8000/jobs`, or filter it with `http://localhost:8000/jobs?city=Pune&q=analyst`. Responses are JSON, filtered to fresher-friendly roles, and sorted newest first.

## Tests

Install pytest and run the exact test command used by the assignment:

```bash
python -m pip install pytest
pytest -q
```

The repository includes `pytest.ini` so the console-script invocation can import the local `jobfeed` package.

## Container deployment

Build and run the included container with `docker build -t job-feed .` and `docker run --rm -p 8000:8000 job-feed`. The application reads the `PORT` environment variable for platforms that inject a port. For a public deployment, use a Python- or Docker-capable host and configure its health check to request `/jobs`.

The repository is public on GitHub, but no live hosting deployment has been completed.
