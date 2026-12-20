# housing-price-orchestrator

FastAPI REST API that orchestrates housing price predictions against the MLFlow model server.

## Overview

Receives single and batch price prediction requests, builds the model input,
calls the MLFlow model provider, and returns the predicted price(s). View models
and the MLFlow provider are shared with the UI via the `providers` workspace package.

## Quick Start

```bash
# Install dependencies
uv sync

# Run tests
uv run pytest -v

# Start the API
uv run fastapi run src/main.py --port 8000
```

## API

- `POST /api/v1/price/predict` — single prediction
- `POST /api/v1/price/predict/batch` — batch predictions

## Project Structure

```
housing-price-orchestrator/
├── src/
│   ├── main.py                  # FastAPI app and endpoints
│   ├── service/
│   │   └── pricing_service.py   # Business logic (request → model → DTO)
│   └── shared/
│       ├── config/              # Config loading and env var resolution
│       ├── dto/                 # Data Transfer Objects
│       └── data_model_base.py   # DTOBase
├── tests/
│   ├── unit/
│   └── integration/
├── Dockerfile
├── pyproject.toml
└── README.md
```

View models and the HTTP providers live in the shared `providers` workspace
package (`providers.view`, `providers.provider`).

## Docker

```bash
# Build (from the housing-price-orchestrator directory; the project_root additional context provides the
# shared `providers` package and the root lockfile)
docker build --build-context project_root=.. -t housing-price-orchestrator .
```

The same context is used by `compose.yaml` (`additional_contexts: project_root: .`).
