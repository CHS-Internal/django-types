from collections.abc import Callable, Iterable
from typing import Any, Generic, Literal, TypeVar, overload

from django.core.validators import _ValidatorCallable
from django.db.models import Choices
from django.db.models.expressions import Combinable
from django.db.models.fields import Field, _ChoicesFor, _ErrorMessagesMapping
from django.db.models.fields.mixins import CheckFieldDefaultMixin
from django.utils.functional import _StrOrPromise

__all__ = ["ArrayField"]

_V = TypeVar("_V", bound=Any | None)

class ArrayField(CheckFieldDefaultMixin, Field[_V | Combinable, _V], Generic[_V]):
    empty_strings_allowed: bool = ...
    size: int | None = ...
    default_validators: Any = ...
    from_db_value: Any = ...
    base_field: Field[_V, _V] = ...
    @overload
    def __new__(
        cls,
        base_field: Field[Any, _V],
        size: int | None = ...,
        verbose_name: _StrOrPromise | None = ...,
        *,
        name: str | None = ...,
        primary_key: bool = ...,
        max_length: int | None = ...,
        unique: bool = ...,
        blank: bool = ...,
        null: Literal[False] = False,
        db_index: bool = ...,
        default: list[_V] | Callable[[], list[_V]] = ...,
        editable: bool = ...,
        auto_created: bool = ...,
        serialize: bool = ...,
        unique_for_date: str | None = ...,
        unique_for_month: str | None = ...,
        unique_for_year: str | None = ...,
        choices: _ChoicesFor[list[_V], Choices] = ...,
        help_text: _StrOrPromise = ...,
        db_column: str | None = ...,
        db_tablespace: str | None = ...,
        validators: Iterable[_ValidatorCallable] = ...,
        error_messages: _ErrorMessagesMapping | None = ...,
        **kwargs: object,
    ) -> ArrayField[list[_V]]: ...
    @overload
    def __new__(
        cls,
        base_field: Field[Any, _V],
        size: int | None = ...,
        verbose_name: _StrOrPromise | None = ...,
        *,
        name: str | None = ...,
        primary_key: bool = ...,
        max_length: int | None = ...,
        unique: bool = ...,
        blank: bool = ...,
        null: Literal[True],
        db_index: bool = ...,
        default: list[_V] | Callable[[], list[_V]] | None = ...,
        editable: bool = ...,
        auto_created: bool = ...,
        serialize: bool = ...,
        unique_for_date: str | None = ...,
        unique_for_month: str | None = ...,
        unique_for_year: str | None = ...,
        choices: _ChoicesFor[list[_V], Choices] = ...,
        help_text: _StrOrPromise = ...,
        db_column: str | None = ...,
        db_tablespace: str | None = ...,
        validators: Iterable[_ValidatorCallable] = ...,
        error_messages: _ErrorMessagesMapping | None = ...,
        **kwargs: object,
    ) -> ArrayField[list[_V] | None]: ...
    @property
    def description(self) -> str: ...  # type: ignore [override]
    def get_transform(self, name: Any) -> Any: ...
    def cast_db_type(self, connection: Any) -> str: ...
    def get_placeholder_sql(self, value: Any, compiler: Any, connection: Any) -> tuple[str, Any]: ...
    def get_db_prep_value(self, value: Any, connection: Any, prepared: bool = False) -> Any: ...
    def value_to_string(self, obj: Any) -> str: ...
    def slice_expression(self, expression: Any, start: int, length: int | None) -> Any: ...
