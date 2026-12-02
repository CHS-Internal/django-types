from typing import Any

from django.db.backends.base.schema import BaseDatabaseSchemaEditor as BaseDatabaseSchemaEditor

# SQL templates that are plain strings are inherited from BaseDatabaseSchemaEditor.
class DatabaseSchemaEditor(BaseDatabaseSchemaEditor):
    @property
    def sql_delete_check(self) -> str: ...  # type: ignore [override]
    def quote_value(self, value: Any) -> str: ...
