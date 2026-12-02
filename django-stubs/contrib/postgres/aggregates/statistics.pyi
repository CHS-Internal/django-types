from typing import Any

from django.db.models.aggregates import Aggregate
from django.db.models.expressions import Combinable
from django.db.models.fields import Field
from django.db.models.query_utils import Q

__all__ = [
    "Corr",
    "CovarPop",
    "RegrAvgX",
    "RegrAvgY",
    "RegrCount",
    "RegrIntercept",
    "RegrR2",
    "RegrSXX",
    "RegrSXY",
    "RegrSYY",
    "RegrSlope",
    "StatAggregate",
]

class StatAggregate(Aggregate):
    def __init__(
        self,
        y: Combinable | str,
        x: Combinable | str,
        output_field: Field[Any, Any] | None = None,
        filter: Q | None = None,
        default: Any | None = None,
    ) -> None: ...

class Corr(StatAggregate): ...

class CovarPop(StatAggregate):
    def __init__(
        self,
        y: Combinable | str,
        x: Combinable | str,
        sample: bool = False,
        filter: Q | None = None,
        default: Any | None = None,
    ) -> None: ...

class RegrAvgX(StatAggregate): ...
class RegrAvgY(StatAggregate): ...
class RegrCount(StatAggregate): ...
class RegrIntercept(StatAggregate): ...
class RegrR2(StatAggregate): ...
class RegrSlope(StatAggregate): ...
class RegrSXX(StatAggregate): ...
class RegrSXY(StatAggregate): ...
class RegrSYY(StatAggregate): ...
