from django.db.backends.base.features import BaseDatabaseFeatures
from django.utils.functional import cached_property

# Flags set as plain class attributes are inherited from BaseDatabaseFeatures with the same type.
class DatabaseFeatures(BaseDatabaseFeatures):
    supports_transactions: bool = ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_uuid7_function(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def django_test_skips(self) -> dict[str, set[str]]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def introspected_field_types(self) -> dict[str, str]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @property
    def max_query_params(self) -> int: ...  # type: ignore[override]  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_json_field(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @property
    def can_introspect_json_field(self) -> bool: ...  # type: ignore[override]  # pyright: ignore[reportIncompatibleVariableOverride]
    @property
    def has_json_object_function(self) -> bool: ...  # type: ignore[override]  # pyright: ignore[reportIncompatibleVariableOverride]
    @property
    def supports_uuid4_function_in_default(self) -> bool: ...  # type: ignore[override]  # pyright: ignore[reportIncompatibleVariableOverride]
