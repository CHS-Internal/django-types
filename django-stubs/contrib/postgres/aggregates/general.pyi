from typing import Any

from django.db.models.aggregates import Aggregate
from django.db.models.aggregates import StringAgg as _StringAgg
from django.db.models.expressions import Combinable

__all__ = ["ArrayAgg", "BitAnd", "BitOr", "BitXor", "BoolAnd", "BoolOr", "JSONBAgg", "StringAgg"]

class ArrayAgg(Aggregate): ...

# Deprecated in Django 6.0 in favor of django.db.models.BitAnd/BitOr/BitXor, which they subclass.
class BitAnd(Aggregate):
    def __init__(self, expression: Combinable | str, **extra: Any) -> None: ...

class BitOr(Aggregate):
    def __init__(self, expression: Combinable | str, **extra: Any) -> None: ...

class BitXor(Aggregate):
    def __init__(self, expression: Combinable | str, **extra: Any) -> None: ...

class BoolAnd(Aggregate): ...
class BoolOr(Aggregate): ...
class JSONBAgg(Aggregate): ...

# Deprecated in Django 6.0 in favor of django.db.models.StringAgg.
class StringAgg(_StringAgg):
    def __init__(self, expression: Combinable | str, delimiter: str | Combinable, **extra: Any) -> None: ...
