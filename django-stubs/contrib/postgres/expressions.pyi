from typing import Any

from django.db.models.expressions import Subquery
from django.db.models.query import QuerySet

class ArraySubquery(Subquery):
    def __init__(self, queryset: QuerySet[Any], **kwargs: Any) -> None: ...
