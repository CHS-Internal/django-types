from typing import Any

from django.db.backends.base.features import BaseDatabaseFeatures as BaseDatabaseFeatures
from django.utils.functional import cached_property

# Flags set as plain class attributes are inherited from BaseDatabaseFeatures with the same type.
class DatabaseFeatures(BaseDatabaseFeatures):
    empty_fetchmany_value: Any = ...
    @cached_property
    def minimum_database_version(self) -> tuple[int, ...]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def test_collations(self) -> dict[str, str | None]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def django_test_skips(self) -> dict[str, set[str]]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def allows_auto_pk_0(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def update_can_self_select(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def can_introspect_foreign_keys(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def introspected_field_types(self) -> dict[str, str]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def can_return_columns_from_insert(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @property
    def can_return_rows_from_bulk_insert(self) -> bool: ...  # type: ignore[override]  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def has_zoneinfo_database(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def is_sql_auto_is_null_enabled(self) -> bool: ...
    @cached_property
    def has_select_for_update_of(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supported_explain_formats(self) -> set[str]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_transactions(self) -> bool: ...
    @cached_property
    def ignores_table_name_case(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_default_in_lead_lag(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def can_introspect_json_field(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_index_column_ordering(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_expression_indexes(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def has_native_uuid_field(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def allows_group_by_selected_pks(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_any_value(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_uuid4_function(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @property
    def supports_uuid4_function_in_default(self) -> bool: ...  # type: ignore[override]  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_uuid7_function(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
