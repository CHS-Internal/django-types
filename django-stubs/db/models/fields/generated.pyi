from collections.abc import Iterable
from typing import Any, Literal, TypeVar, overload

from django.core.validators import _ValidatorCallable
from django.db.models import Choices, Expression, ForeignObjectRel
from django.db.models.expressions import Col, Combinable
from django.utils.functional import _StrOrPromise, cached_property
from typing_extensions import Never

from . import Field, _ChoicesFor, _ErrorMessagesMapping
from .mixins import CheckFieldDefaultMixin

_GT = TypeVar("_GT", bound=Any | None)

class GeneratedField(CheckFieldDefaultMixin, Field[Never, _GT]):
    generated: bool
    db_returning: Literal[True]
    expression: Combinable | Expression
    output_field: Field[Any, _GT]
    db_persist: bool

    @overload
    def __new__(
        cls,
        *,
        expression: Combinable | Expression,
        output_field: Field[Any, _GT],
        db_persist: bool,
        #
        verbose_name: _StrOrPromise | None = ...,
        name: str | None = ...,
        primary_key: bool = ...,
        max_length: int | None = ...,
        unique: bool = ...,
        blank: Literal[True] = ...,
        null: Literal[False] = False,
        db_index: bool = ...,
        rel: ForeignObjectRel | None = ...,
        editable: Literal[False] = ...,
        serialize: bool = ...,
        unique_for_date: str | None = ...,
        unique_for_month: str | None = ...,
        unique_for_year: str | None = ...,
        choices: _ChoicesFor[Any, Choices] = ...,
        help_text: _StrOrPromise = ...,
        db_column: str | None = ...,
        db_tablespace: str | None = ...,
        auto_created: bool = ...,
        validators: Iterable[_ValidatorCallable] = ...,
        error_messages: _ErrorMessagesMapping | None = ...,
        db_comment: str | None = ...,
        **kwargs: object,
    ) -> GeneratedField[_GT]: ...
    @overload
    def __new__(
        cls,
        *,
        expression: Combinable | Expression,
        output_field: Field[Any, _GT],
        db_persist: bool,
        #
        verbose_name: _StrOrPromise | None = ...,
        name: str | None = ...,
        primary_key: bool = ...,
        max_length: int | None = ...,
        unique: bool = ...,
        blank: Literal[True] = ...,
        null: Literal[True],
        db_index: bool = ...,
        rel: ForeignObjectRel | None = ...,
        editable: Literal[False] = ...,
        serialize: bool = ...,
        unique_for_date: str | None = ...,
        unique_for_month: str | None = ...,
        unique_for_year: str | None = ...,
        choices: _ChoicesFor[Any, Choices] = ...,
        help_text: _StrOrPromise = ...,
        db_column: str | None = ...,
        db_tablespace: str | None = ...,
        auto_created: bool = ...,
        validators: Iterable[_ValidatorCallable] = ...,
        error_messages: _ErrorMessagesMapping | None = ...,
        db_comment: str | None = ...,
        **kwargs: object,
    ) -> GeneratedField[_GT | None]: ...
    @property
    def cached_col(self) -> Col: ...
    def generated_sql(self, connection: Any) -> tuple[str, list[Any]]: ...
    @cached_property
    def referenced_fields(self) -> frozenset[Field[Any, Any]]: ...
    def db_type_parameters(self, connection: Any) -> Any: ...

__all__ = ["GeneratedField"]
