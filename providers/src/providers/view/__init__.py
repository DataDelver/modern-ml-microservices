"""Common view models shared by the housing-price services."""

from providers.view.base import ViewBase
from providers.view.housing_price import (
    PricePredictionBatchRequest,
    PricePredictionBatchResponse,
    PricePredictionRequest,
    PricePredictionResponse,
)
from providers.view.mlflow_view import MLFlowPredictionsView

__all__ = [
    'ViewBase',
    'PricePredictionRequest',
    'PricePredictionBatchRequest',
    'PricePredictionResponse',
    'PricePredictionBatchResponse',
    'MLFlowPredictionsView',
]
