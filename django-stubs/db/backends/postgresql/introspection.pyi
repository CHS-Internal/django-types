from typing import Any, NamedTuple

from django.db.backends.base.introspection import BaseDatabaseIntrospection as BaseDatabaseIntrospection

class FieldInfo(NamedTuple):
    name: Any
    type_code: Any
    display_size: Any
    internal_size: Any
    precision: Any
    scale: Any
    null_ok: Any
    default: Any
    collation: Any
    is_autofield: Any
    comment: Any

class TableInfo(NamedTuple):
    name: Any
    type: Any
    comment: Any

class DatabaseIntrospection(BaseDatabaseIntrospection):
    data_types_reverse: dict[int, str] = ...
    index_default_access_method: str = ...
    ignored_tables: list[str] = ...
    on_delete_types: dict[str, Any] = ...
    def get_field_type(self, data_type: Any, description: Any) -> Any: ...
    def get_table_list(self, cursor: Any) -> list[TableInfo]: ...  # type: ignore[override]
    def get_table_description(self, cursor: Any, table_name: str) -> list[FieldInfo]: ...  # type: ignore[override]
    def get_sequences(self, cursor: Any, table_name: str, table_fields: Any = ()) -> list[dict[str, Any]]: ...
    def get_relations(self, cursor: Any, table_name: str) -> dict[str, tuple[str, str, Any]]: ...
    def get_constraints(self, cursor: Any, table_name: str) -> dict[str, dict[str, Any]]: ...
