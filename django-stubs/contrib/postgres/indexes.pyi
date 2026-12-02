from collections.abc import Sequence
from typing import Any

from django.db.backends.base.schema import BaseDatabaseSchemaEditor
from django.db.models import Func, Index
from django.db.models.query_utils import Q
from django.utils.functional import cached_property

from .utils import CheckPostgresInstalledMixin

__all__ = ["BTreeIndex", "BloomIndex", "BrinIndex", "GinIndex", "GistIndex", "HashIndex", "SpGistIndex"]

class PostgresIndex(CheckPostgresInstalledMixin, Index):
    @cached_property
    def max_name_length(self) -> int: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    def check_supported(self, schema_editor: BaseDatabaseSchemaEditor) -> None: ...
    def get_with_params(self) -> list[str]: ...

class BloomIndex(PostgresIndex):
    length: int | None
    columns: Sequence[int]
    def __init__(
        self,
        *expressions: Any,
        length: int | None = None,
        columns: Sequence[int] = (),
        fields: Sequence[str] = ...,
        name: str | None = ...,
        db_tablespace: str | None = ...,
        opclasses: Sequence[str] = ...,
        condition: Q | None = ...,
        include: str | Sequence[str] | None = ...,
    ) -> None: ...

class BrinIndex(PostgresIndex):
    autosummarize: bool | None
    pages_per_range: int | None
    def __init__(
        self,
        *expressions: Any,
        autosummarize: bool | None = None,
        pages_per_range: int | None = None,
        fields: Sequence[str] = ...,
        name: str | None = ...,
        db_tablespace: str | None = ...,
        opclasses: Sequence[str] = ...,
        condition: Q | None = ...,
        include: str | Sequence[str] | None = ...,
    ) -> None: ...

class BTreeIndex(PostgresIndex):
    fillfactor: int | None
    deduplicate_items: bool | None
    def __init__(
        self,
        *expressions: Any,
        fillfactor: int | None = None,
        deduplicate_items: bool | None = None,
        fields: Sequence[str] = ...,
        name: str | None = ...,
        db_tablespace: str | None = ...,
        opclasses: Sequence[str] = ...,
        condition: Q | None = ...,
        include: str | Sequence[str] | None = ...,
    ) -> None: ...

class GinIndex(PostgresIndex):
    fastupdate: bool | None
    gin_pending_list_limit: int | None
    def __init__(
        self,
        *expressions: Any,
        fastupdate: bool | None = None,
        gin_pending_list_limit: int | None = None,
        fields: Sequence[str] = ...,
        name: str | None = ...,
        db_tablespace: str | None = ...,
        opclasses: Sequence[str] = ...,
        condition: Q | None = ...,
        include: str | Sequence[str] | None = ...,
    ) -> None: ...

class GistIndex(PostgresIndex):
    buffering: bool | None
    fillfactor: int | None
    def __init__(
        self,
        *expressions: Any,
        buffering: bool | None = None,
        fillfactor: int | None = None,
        fields: Sequence[str] = ...,
        name: str | None = ...,
        db_tablespace: str | None = ...,
        opclasses: Sequence[str] = ...,
        condition: Q | None = ...,
        include: str | Sequence[str] | None = ...,
    ) -> None: ...

class HashIndex(PostgresIndex):
    fillfactor: int | None
    def __init__(
        self,
        *expressions: Any,
        fillfactor: int | None = None,
        fields: Sequence[str] = ...,
        name: str | None = ...,
        db_tablespace: str | None = ...,
        opclasses: Sequence[str] = ...,
        condition: Q | None = ...,
        include: str | Sequence[str] | None = ...,
    ) -> None: ...

class SpGistIndex(PostgresIndex):
    fillfactor: int | None
    def __init__(
        self,
        *expressions: Any,
        fillfactor: int | None = None,
        fields: Sequence[str] = ...,
        name: str | None = ...,
        db_tablespace: str | None = ...,
        opclasses: Sequence[str] = ...,
        condition: Q | None = ...,
        include: str | Sequence[str] | None = ...,
    ) -> None: ...

class OpClass(Func):
    template: str = ...
    constraint_validation_compatible: bool
    def __init__(
        self,
        expression: Any,
        name: str,
    ) -> None: ...
