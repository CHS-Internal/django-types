from typing import Any

from django.db.backends.base.schema import BaseDatabaseSchemaEditor as BaseDatabaseSchemaEditor

# SQL templates that are plain strings are inherited from BaseDatabaseSchemaEditor.
class DatabaseSchemaEditor(BaseDatabaseSchemaEditor):
    def quote_value(self, value: Any) -> str: ...
    def normalize_name(self, name: str) -> str: ...
