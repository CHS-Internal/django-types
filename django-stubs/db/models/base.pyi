from collections.abc import Callable, Collection, Iterable, Sequence
from typing import Any, ClassVar, TypeVar, overload

from django.core.checks.messages import CheckMessage
from django.core.exceptions import MultipleObjectsReturned as BaseMultipleObjectsReturned
from django.core.exceptions import ObjectDoesNotExist, ObjectNotUpdated, ValidationError
from django.db.models.constraints import BaseConstraint
from django.db.models.fetch_modes import FetchMode
from django.db.models.fields import Field
from django.db.models.manager import Manager
from django.db.models.options import Options
from django.db.models.query import QuerySet
from typing_extensions import Self

class Deferred: ...

DEFERRED: Deferred

def subclass_exception(
    name: str, bases: tuple[type[BaseException], ...], module: str, attached_to: type[Any]
) -> type[BaseException]: ...

class ModelStateFieldsCacheDescriptor:
    def __get__(self, instance: ModelState | None, cls: type[ModelState] | None = None) -> Any: ...

class ModelStateFetchModeDescriptor:
    def __get__(self, instance: ModelState | None, cls: type[ModelState] | None = None) -> Any: ...

class ModelState:
    db: str | None = ...
    adding: bool = ...
    fields_cache: ModelStateFieldsCacheDescriptor = ...
    fetch_mode: ModelStateFetchModeDescriptor = ...
    peers: tuple[Any, ...]
    def __del__(self) -> None: ...

_M = TypeVar("_M", bound=Model)

class _DefaultManager:
    # Declared on the metaclass and without __set__, so a model's own `objects`
    # (any manager type) shadows it with no override conflict; instance access
    # stays an error, as Django's ManagerDescriptor raises there.
    @overload
    def __get__(self, instance: type[_M], owner: type[ModelBase]) -> Manager[_M]: ...
    # mypy binds a metaclass descriptor as (None, cls).
    @overload
    def __get__(self, instance: None, owner: type[_M]) -> Manager[_M]: ...

_MB = TypeVar("_MB", bound=ModelBase)

class ModelBase(type):
    objects: ClassVar[_DefaultManager]
    def __new__(cls: type[_MB], name: str, bases: tuple[type, ...], attrs: dict[str, Any], **kwargs: Any) -> _MB: ...
    def add_to_class(cls, name: str, value: Any) -> None: ...

class Model(metaclass=ModelBase):
    DoesNotExist: ClassVar[type[ObjectDoesNotExist]]
    MultipleObjectsReturned: ClassVar[type[BaseMultipleObjectsReturned]]
    NotUpdated: ClassVar[type[ObjectNotUpdated]]
    _meta: ClassVar[Options[Self]]
    _default_manager: ClassVar[Manager[Self]]

    pk: Any = ...
    _state: ModelState
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    @classmethod
    def add_to_class(cls, name: str, value: Any) -> Any: ...
    @classmethod
    def from_db(
        cls,
        db: str | None,
        field_names: Collection[str],
        values: Collection[Any],
        *,
        fetch_mode: FetchMode | None = None,
    ) -> Self: ...
    def serializable_value(self, field_name: str) -> Any: ...
    def prepare_database_save(self, field: Field[Any, Any]) -> Any: ...
    def date_error_message(self, lookup_type: str, field_name: str, unique_for: str) -> ValidationError: ...
    def get_constraints(self) -> list[tuple[type[Model], Sequence[BaseConstraint]]]: ...
    def delete(self, using: Any = ..., keep_parents: bool = ...) -> tuple[int, dict[str, int]]: ...
    async def adelete(self, using: Any = ..., keep_parents: bool = ...) -> tuple[int, dict[str, int]]: ...
    def full_clean(
        self,
        exclude: Collection[str] | None = ...,
        validate_unique: bool = ...,
        validate_constraints: bool = ...,
    ) -> None: ...
    def clean(self) -> None: ...
    def clean_fields(self, exclude: Collection[str] | None = ...) -> None: ...
    def validate_unique(self, exclude: Collection[str] | None = ...) -> None: ...
    def validate_constraints(self, exclude: Collection[str] | None = ...) -> None: ...
    def unique_error_message(
        self,
        model_class: type[Self],
        unique_check: Collection[Callable[..., Any] | str],
    ) -> ValidationError: ...
    def save(
        self,
        *,
        force_insert: bool = ...,
        force_update: bool = ...,
        using: str | None = ...,
        update_fields: Iterable[str] | None = ...,
    ) -> None: ...
    async def asave(
        self,
        *,
        force_insert: bool = ...,
        force_update: bool = ...,
        using: str | None = ...,
        update_fields: Iterable[str] | None = ...,
    ) -> None: ...
    def save_base(
        self,
        raw: bool = ...,
        force_insert: bool = ...,
        force_update: bool = ...,
        using: str | None = ...,
        update_fields: Iterable[str] | None = ...,
    ) -> Any: ...
    def refresh_from_db(
        self,
        using: str | None = ...,
        fields: Iterable[str] | None = ...,
        from_queryset: QuerySet[Self] | None = ...,
    ) -> None: ...
    async def arefresh_from_db(
        self,
        using: str | None = ...,
        fields: Iterable[str] | None = ...,
        from_queryset: QuerySet[Self] | None = ...,
    ) -> None: ...
    def get_deferred_fields(self) -> set[str]: ...
    @classmethod
    def check(cls, **kwargs: Any) -> list[CheckMessage]: ...
    def __getstate__(self) -> dict[Any, Any]: ...

def method_set_order(self: Model, ordered_obj: type[Model], id_list: list[Any], using: str | None = None) -> None: ...
def method_get_order(self: Model, ordered_obj: type[Model]) -> list[Any]: ...
def make_foreign_order_accessors(model: type[Model], related_model: type[Model]) -> None: ...
def model_unpickle(model_id: tuple[str, str] | type[Model]) -> Model: ...
