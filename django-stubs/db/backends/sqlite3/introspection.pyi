from typing import Any, NamedTuple

from django.db.backends.base.introspection import BaseDatabaseIntrospection

field_size_re: Any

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
    pk: Any
    has_json_constraint: Any

def get_field_size(name: str) -> int | None: ...

class FlexibleFieldLookupDict:
    base_data_types_reverse: Any = ...
    def __getitem__(self, key: str) -> Any: ...

class DatabaseIntrospection(BaseDatabaseIntrospection):
    def get_table_description(self, cursor: Any, table_name: str) -> list[FieldInfo]: ...  # type: ignore[override]
    def get_relations(self, cursor: Any, table_name: str) -> dict[str, tuple[str, str, Any]]: ...
    def get_primary_key_columns(self, cursor: Any, table_name: str) -> list[str] | None: ...
