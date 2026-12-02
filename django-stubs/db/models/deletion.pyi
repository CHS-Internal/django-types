from collections.abc import Callable, Collection, Iterable, Iterator, Sequence
from typing import Any

from django.db import IntegrityError
from django.db.models.base import Model
from django.db.models.fields import Field
from django.db.models.options import Options

def CASCADE(
    collector: Collector,
    field: Field[Any, Any],
    sub_objs: Sequence[Model],
    using: str,
) -> None: ...
def SET_NULL(
    collector: Collector,
    field: Field[Any, Any],
    sub_objs: Sequence[Model],
    using: str,
) -> None: ...
def SET_DEFAULT(
    collector: Collector,
    field: Field[Any, Any],
    sub_objs: Sequence[Model],
    using: str,
) -> None: ...
def DO_NOTHING(
    collector: Collector,
    field: Field[Any, Any],
    sub_objs: Sequence[Model],
    using: str,
) -> None: ...
def PROTECT(
    collector: Collector,
    field: Field[Any, Any],
    sub_objs: Sequence[Model],
    using: str,
) -> None: ...
def RESTRICT(
    collector: Collector,
    field: Field[Any, Any],
    sub_objs: Sequence[Model],
    using: str,
) -> None: ...
def SET(value: Any | Callable[[], Any]) -> Callable[[Collector, Field[Any, Any], Sequence[Model], str], None]: ...

class DatabaseOnDelete:
    operation: str
    forced_collector: Callable[..., None] | None
    __name__: str
    def __init__(self, operation: str, name: str, forced_collector: Callable[..., None] | None = None) -> None: ...
    # DO_NOTHING bound as a method: the instance itself fills the collector slot.
    def __call__(collector, field: Field[Any, Any], sub_objs: Sequence[Model], using: str) -> None: ...  # pyright: ignore[reportSelfClsParameterName]
    def on_delete_sql(self, schema_editor: Any) -> str: ...

DB_CASCADE: DatabaseOnDelete
DB_SET_DEFAULT: DatabaseOnDelete
DB_SET_NULL: DatabaseOnDelete
SKIP_COLLECTION: frozenset[Callable[..., Any]]

def get_candidate_relations_to_delete(
    opts: Options[Any],
) -> Iterable[Field[Any, Any]]: ...

class ProtectedError(IntegrityError):
    protected_objects: set[Model]
    def __init__(self, msg: str, protected_objects: set[Model]) -> None: ...

class RestrictedError(IntegrityError):
    restricted_objects: set[Model]
    def __init__(self, msg: str, restricted_objects: set[Model]) -> None: ...

class Collector:
    using: str
    origin: Any
    force_collection: bool
    data: Any
    field_updates: dict[tuple[Field[Any, Any], Any], list[Model]]
    restricted_objects: dict[type[Model], dict[Field[Any, Any], set[Model]]]
    fast_deletes: list[Any]
    dependencies: dict[type[Model], set[type[Model]]]
    def __init__(self, using: str, origin: Any = None, force_collection: bool = False) -> None: ...
    def add(
        self,
        objs: Collection[Model],
        source: type[Model] | None = None,
        nullable: bool = False,
        reverse_dependency: bool = False,
    ) -> list[Model]: ...
    def add_dependency(self, model: type[Model], dependency: type[Model], reverse_dependency: bool = False) -> None: ...
    def add_field_update(self, field: Field[Any, Any], value: Any, objs: Iterable[Model]) -> None: ...
    def add_restricted_objects(self, field: Field[Any, Any], objs: Iterable[Model]) -> None: ...
    def clear_restricted_objects_from_set(self, model: type[Model], objs: set[Model]) -> None: ...
    def clear_restricted_objects_from_queryset(self, model: type[Model], qs: Any) -> None: ...
    def can_fast_delete(
        self,
        objs: Model | Iterable[Model],
        from_field: Field[Any, Any] | None = None,
    ) -> bool: ...
    def get_del_batches(
        self, objs: Sequence[Model], fields: Iterable[Field[Any, Any]]
    ) -> Sequence[Sequence[Model]]: ...
    def collect(
        self,
        objs: Collection[Model | None],
        source: type[Model] | None = None,
        nullable: bool = False,
        collect_related: bool = True,
        source_attr: str | None = None,
        reverse_dependency: bool = False,
        keep_parents: bool = False,
        fail_on_restricted: bool = True,
    ) -> None: ...
    def instances_with_model(self) -> Iterator[tuple[type[Model], Model]]: ...
    def sort(self) -> None: ...
    def delete(self) -> tuple[int, dict[str, int]]: ...
