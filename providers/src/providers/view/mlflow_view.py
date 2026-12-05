from typing import Any

from providers.view.base import ViewBase


class MLFlowPredictionsView(ViewBase):
    """View model wrapping the predictions returned by an MLFlow model."""

    predictions: list[Any]
    """List of predictions returned by the MLFlow model."""
