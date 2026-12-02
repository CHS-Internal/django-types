from collections.abc import Sequence
from typing import Any

from django.db.models import Model, Prefetch
from django.db.models.query import QuerySet
from typing_extensions import override

class GenericPrefetch(Prefetch[Any]):
    def __init__(self, lookup: str, querysets: Sequence[QuerySet[Model]], to_attr: str | None = None) -> None: ...
    @override
    def __getstate__(self) -> dict[str, Any]: ...
    @override
    def get_current_querysets(self, level: int) -> list[QuerySet[Any]] | None: ...
