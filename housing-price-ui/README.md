# Housing Price UI

Streamlit-based web interface for the housing price prediction orchestrator.

## Overview

This application provides a user-friendly form to input property details and get price predictions by communicating with the [housing-price-orchestrator](../housing-price-orchestrator/) via HTTP.

## Quick Start

### Local Development

```bash
# Install dependencies
uv sync

# Run tests
uv run pytest -v

# Start the Streamlit app
uv run streamlit run src/main.py --server.port 8501
```

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `ORCHESTRATOR_URL` | `http://localhost:8000` | Base URL of the orchestrator API |

### Docker

```bash
# Build (from the housing-price-ui directory; the project_root additional context provides the
# shared `providers` package and the root lockfile)
docker build --build-context project_root=.. -t housing-price-ui .

# Run
docker run -p 8501:8501 -e ORCHESTRATOR_URL=http://host.docker.internal:8000 housing-price-ui
```

The same context is used by `compose.yaml` (`additional_contexts: project_root: .`).

## Project Structure

```
housing-price-ui/
├── src/
│   ├── config/
│   │   └── settings.py      # Pydantic settings (env-based config)
│   ├── ui/
│   │   └── app.py         # Streamlit UI with form and prediction logic
│   └── main.py            # Entry point
├── tests/
│   └── unit/
│       ├── test_app.py
│       └── test_settings.py
├── Dockerfile
├── pyproject.toml
└── README.md
```

The Pydantic view models and the `HousingPriceProvider` client is provided by the
shared `providers` workspace package (see [`../providers/`](../providers/)).

## Architecture

- **View models** (`providers.view`) — Pydantic request/response models shared with the orchestrator
- **Client** (`providers.provider.HousingPriceProvider`) — Async `httpx` client for single and batch predictions
- **Config** ([settings.py](src/config/settings.py)) — Environment-based configuration via `pydantic-settings`
- **UI** ([app.py](src/ui/app.py)) — Streamlit form organized into expandable sections (Sales, Lot, Neighborhood, Structure, Exterior, Basement, Heating, Living Space, Garage, Porch)
