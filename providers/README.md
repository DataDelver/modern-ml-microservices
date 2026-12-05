# providers

Shared library for the housing-price microservices.

Contains the common view models and HTTP providers used by the
`housing-price-ui` and `housing-price-orchestrator` services. The package is
organized per domain: each domain gets a view module (request/response
models) and a matching provider module (HTTP client), so future domains can
be added alongside the housing-price ones.

- **Views** (`providers.view`) — Pydantic request/response view models:
  - `providers.view.housing_price` — housing-price request/response views:
    `PricePredictionRequest`, `PricePredictionBatchRequest`,
    `PricePredictionResponse`, `PricePredictionBatchResponse`.
  - `providers.view.mlflow_view` — generic MLFlow predictions view
    (`MLFlowPredictionsView`).
  - `providers.view.base` — shared `ViewBase`.
- **Providers** (`providers.provider`) — HTTP clients:
  - `providers.provider.housing_price` — `OrchestratorClient` (calls the
    housing-price orchestrator API).
  - `providers.provider.mlflow_model_provider` — `MLFlowModelProvider`
    (calls the MLFlow model server).
- **Tests** (`providers.tests`) — unit tests mirroring the module layout:
  `test_housing_price_views.py`, `test_housing_price_client.py` and
  `test_mlflow_model_provider.py`.

To add a new domain, create `providers/view/<domain>.py` and
`providers/provider/<domain>.py`, export them from the package `__init__.py`
files, and add matching tests in `providers/tests/`.

## Usage

Both sub projects declare it as a uv workspace dependency:

```toml
dependencies = ["providers>=0.1.0"]

[tool.uv.sources]
providers = { workspace = true }
```

Then import from the package, e.g. `from providers.view import PricePredictionRequest`
or `from providers.provider import MLFlowModelProvider`.

## Testing

The tests live in `providers/tests/` and run from the repository root via
`just test` (root pytest config covers `providers/tests` and
`housing-price-orchestrator/tests`). They can also be run inside this
directory with `uv run pytest`.
