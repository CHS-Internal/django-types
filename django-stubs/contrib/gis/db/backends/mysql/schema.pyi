from typing import Any

from django.db.backends.mysql.schema import DatabaseSchemaEditor as DatabaseSchemaEditor

logger: Any

class MySQLGISSchemaEditor(DatabaseSchemaEditor):
    sql_add_spatial_index: str = ...
    def remove_field(self, model: Any, field: Any) -> None: ...
