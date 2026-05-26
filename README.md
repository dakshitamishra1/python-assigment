# FastBox Delivery Simulator

FastBox is a small Python/FastAPI backend for the delivery-system assignment. It
loads warehouse, agent, and package data from JSON, assigns every package to the
nearest available agent, simulates pickup and delivery, and writes a final
`report.json`.

## Setup

Install dependencies with `uv`:

```bash
uv sync
```

If `uv` is unavailable, the project can also run in any Python 3.11+
environment with the dependencies listed in `pyproject.toml`.

## Run The Simulator

Run the assignment-compatible file flow:

```bash
uv run python -m app.main
```

This reads `data.json`, generates `report.json`, and stores the run in
`fastbox.db` using SQLModel tables with UUID primary keys.

## Run The API

```bash
uv run uvicorn app.main:app --reload
```

Endpoints:

- `POST /api/v1/delivery/simulate`: simulate directly from a JSON request body.
- `POST /api/v1/delivery/simulate-file`: read `data.json`, write `report.json`.
- `GET /api/v1/delivery/report/latest`: return the latest generated report.
- `GET /api/v1/delivery/runs`: list stored simulation runs.

## Report Format

The output follows the assignment format:

```json
{
    "A1": {
        "packages_delivered": 2,
        "total_distance": 85.32,
        "efficiency": 42.66
    },
    "best_agent": "A1"
}
```

Agents with no delivered packages have `efficiency` set to `null` and are not
eligible for `best_agent`.

## Tests And Lint

```bash
uv run pytest
uv run ruff check .
uv run ruff format .
```
