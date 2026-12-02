from django.db.backends.base.features import BaseDatabaseFeatures as BaseDatabaseFeatures
from django.utils.functional import cached_property

# Flags set as plain class attributes are inherited from BaseDatabaseFeatures with the same type.
class DatabaseFeatures(BaseDatabaseFeatures):
    supports_transactions: bool = ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_uuid7_function(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def supports_uuid7_function_shift(self) -> bool: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def django_test_skips(self) -> dict[str, set[str]]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def django_test_expected_failures(self) -> set[str]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def uses_server_side_binding(self) -> bool: ...
    @cached_property
    def max_query_params(self) -> int | None: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def prohibits_null_characters_in_text_exception(  # pyright: ignore[reportIncompatibleVariableOverride]
        self,
    ) -> tuple[type[Exception], str]: ...
    @cached_property
    def introspected_field_types(self) -> dict[str, str]: ...  # pyright: ignore[reportIncompatibleVariableOverride]
    @cached_property
    def is_postgresql_16(self) -> bool: ...
    @cached_property
    def is_postgresql_17(self) -> bool: ...
    @cached_property
    def is_postgresql_18(self) -> bool: ...
    @property
    def supports_any_value(self) -> bool: ...  # type: ignore[override]  # pyright: ignore[reportIncompatibleVariableOverride]
    @property
    def supports_virtual_generated_columns(self) -> bool: ...  # type: ignore[override]  # pyright: ignore[reportIncompatibleVariableOverride]
    @property
    def supports_uuid4_function_in_default(self) -> bool: ...  # type: ignore[override]  # pyright: ignore[reportIncompatibleVariableOverride]
