from typing import Any

class OrderableAggMixin:
    allow_order_by: bool
    def __init_subclass__(cls, /, *args: Any, **kwargs: Any) -> None: ...
