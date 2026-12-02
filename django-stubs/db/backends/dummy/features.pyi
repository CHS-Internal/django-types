from django.db.backends.base.features import BaseDatabaseFeatures as BaseDatabaseFeatures

class DummyDatabaseFeatures(BaseDatabaseFeatures):
    supports_transactions: bool = ...  # pyright: ignore[reportIncompatibleVariableOverride]
    uses_savepoints: bool = ...
