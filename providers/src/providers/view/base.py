from pydantic import BaseModel, ConfigDict


class ViewBase(BaseModel):
    """Base class for view models.

    Allows construction/validation from either the field name (snake_case)
    or the wire alias (camelCase/PascalCase), e.g. ``predicted_price=...``
    or ``predictedPrice=...``.
    """

    model_config = ConfigDict(populate_by_name=True)
