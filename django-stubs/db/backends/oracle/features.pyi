from django.db.backends.base.features import BaseDatabaseFeatures as BaseDatabaseFeatures
from django.utils.functional import cached_property

# Flags set as plain class attributes are inherited from BaseDatabaseFeatures with the same type.
class DatabaseFeatures(BaseDatabaseFeatures):
    supports_transactions: bool = ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_json_negative_indexing(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def django_test_skips(self) -> dict[str, set[str]]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def introspected_field_types(self) -> dict[str, str]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def test_collations(self) -> dict[str, str | None]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_collation_on_charfield(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_primitives_in_json_field(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_frame_exclusion(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_boolean_expr_in_select_clause(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_comparing_boolean_expr(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_aggregation_over_interval_types(self) -> bool: ...
    @cached_property
    def bare_select_suffix(self) -> str: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_tuple_lookups(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_uuid4_function(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_uuid4_function_in_default(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_stored_generated_columns(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_bit_aggregations(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
