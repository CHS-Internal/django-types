from collections.abc import Iterator
from typing import Any, NamedTuple

from django.db.migrations.state import ModelState, ProjectState
from django.db.models.base import Model
from django.db.models.fields import Field

class FieldReference(NamedTuple):
    to: Any
    through: Any

COMPILED_REGEX_TYPE: Any

class RegexObject:
    pattern: str = ...
    flags: int = ...
    def __init__(self, obj: Any) -> None: ...

def get_migration_name_timestamp() -> str: ...
def resolve_relation(
    model: str | type[Model], app_label: str | None = None, model_name: str | None = None
) -> tuple[str, str]: ...
def field_references(
    model_tuple: tuple[str, str],
    field: Field[Any, Any],
    reference_model_tuple: tuple[str, str],
    reference_field_name: str | None = None,
    reference_field: Field[Any, Any] | None = None,
) -> FieldReference | bool: ...
def get_references(
    state: ProjectState, model_tuple: tuple[str, str], field_tuple: tuple[Any, ...] = ()
) -> Iterator[tuple[ModelState, str, Field[Any, Any], FieldReference]]: ...
def field_is_referenced(state: ProjectState, model_tuple: tuple[str, str], field_tuple: tuple[Any, ...]) -> bool: ...
