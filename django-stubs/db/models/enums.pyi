import enum
from collections.abc import Sequence
from typing import Any, TypeVar

from django.utils.functional import _StrOrPromise

__all__ = ["Choices", "IntegerChoices", "TextChoices"]

_EnumMemberT = TypeVar("_EnumMemberT")

class ChoicesType(enum.EnumMeta):
    @property
    def names(cls) -> list[str]: ...
    @property
    def labels(cls) -> list[_StrOrPromise]: ...
    def __contains__(self, item: Any) -> bool: ...
    @property
    def values(self: type[_EnumMemberT]) -> Sequence[_EnumMemberT]: ...
    @property
    def choices(self: type[_EnumMemberT]) -> Sequence[tuple[_EnumMemberT, _StrOrPromise]]: ...

class Choices(enum.Enum, metaclass=ChoicesType):  # type: ignore[misc]
    do_not_call_in_templates: bool
    def __str__(self) -> Any: ...
    @property
    def label(self) -> _StrOrPromise: ...
    @property
    def value(self) -> Any: ...

# No __new__(cls, value) here: ty checks each member's assigned value against __new__,
# and `A = "a", "Label"` tuples (split by ChoicesType at runtime) would fail it.
class IntegerChoices(int, Choices):  # type: ignore[misc]
    @property
    def value(self) -> int: ...

class TextChoices(str, Choices):  # type: ignore[misc]
    @property
    def value(self) -> str: ...
