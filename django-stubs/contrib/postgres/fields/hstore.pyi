from collections.abc import Callable, Iterable
from typing import Any, Generic, Literal, TypeVar, overload

from django.core.validators import _ValidatorCallable
from django.db.models import Choices, Field, Transform
from django.db.models.expressions import Combinable, Func
from django.db.models.fields import _ChoicesFor, _ErrorMessagesMapping
from django.db.models.fields.mixins import CheckFieldDefaultMixin
from django.utils.functional import _StrOrPromise

__all__ = ["HStoreField"]

_T = TypeVar("_T", bound=dict[str, str | None] | None)

class HStoreField(CheckFieldDefaultMixin, Field[_T | Combinable, _T], Generic[_T]):
    @overload
    def __new__(
        cls,
        verbose_name: _StrOrPromise | None = ...,
        name: str | None = ...,
        primary_key: bool = ...,
        max_length: int | None = ...,
        unique: bool = ...,
        blank: bool = ...,
        null: Literal[False] = False,
        db_index: bool = ...,
        rel: Any = ...,
        default: dict[str, str | None] | Callable[[], dict[str, str | None]] = ...,
        editable: bool = ...,
        serialize: bool = ...,
        unique_for_date: str | None = ...,
        unique_for_month: str | None = ...,
        unique_for_year: str | None = ...,
        choices: _ChoicesFor[dict[str, str | None], Choices] = ...,
        help_text: _StrOrPromise = ...,
        db_column: str | None = ...,
        db_tablespace: str | None = ...,
        auto_created: bool = ...,
        validators: Iterable[_ValidatorCallable] = ...,
        error_messages: _ErrorMessagesMapping | None = ...,
        db_comment: str | None = ...,
        db_default: dict[str, str | None] | Func = ...,
        **kwargs: object,
    ) -> HStoreField[dict[str, str | None]]: ...
    @overload
    def __new__(
        cls,
        verbose_name: _StrOrPromise | None = ...,
        name: str | None = ...,
        primary_key: bool = ...,
        max_length: int | None = ...,
        unique: bool = ...,
        blank: bool = ...,
        *,
        null: Literal[True],
        db_index: bool = ...,
        rel: Any = ...,
        default: dict[str, str | None] | Callable[[], dict[str, str | None] | None] | None = ...,
        editable: bool = ...,
        serialize: bool = ...,
        unique_for_date: str | None = ...,
        unique_for_month: str | None = ...,
        unique_for_year: str | None = ...,
        choices: _ChoicesFor[dict[str, str | None], Choices] = ...,
        help_text: _StrOrPromise = ...,
        db_column: str | None = ...,
        db_tablespace: str | None = ...,
        auto_created: bool = ...,
        validators: Iterable[_ValidatorCallable] = ...,
        error_messages: _ErrorMessagesMapping | None = ...,
        db_comment: str | None = ...,
        db_default: dict[str, str | None] | Func | None = ...,
        **kwargs: object,
    ) -> HStoreField[dict[str, str | None] | None]: ...
    def get_transform(self, name: Any) -> Any: ...
    def value_to_string(self, obj: Any) -> str: ...

class KeyTransform(Transform):
    def __init__(self, key_name: str, *args: Any, **kwargs: Any) -> None: ...
    def as_sql(self, compiler: Any, connection: Any) -> Any: ...

class KeyTransformFactory:
    def __init__(self, key_name: str) -> None: ...
    def __call__(self, *args: Any, **kwargs: Any) -> KeyTransform: ...

class KeysTransform(Transform): ...
class ValuesTransform(Transform): ...
