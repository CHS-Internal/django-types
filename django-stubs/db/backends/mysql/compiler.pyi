from typing import Any

from django.db.models.sql.compiler import SQLAggregateCompiler as SQLAggregateCompiler
from django.db.models.sql.compiler import SQLCompiler as SQLCompiler
from django.db.models.sql.compiler import SQLDeleteCompiler as BaseSQLDeleteCompiler
from django.db.models.sql.compiler import SQLInsertCompiler as SQLInsertCompiler
from django.db.models.sql.compiler import SQLUpdateCompiler as BaseSQLUpdateCompiler

__all__ = [
    "SQLAggregateCompiler",
    "SQLCompiler",
    "SQLDeleteCompiler",
    "SQLInsertCompiler",
    "SQLUpdateCompiler",
]

class SQLDeleteCompiler(BaseSQLDeleteCompiler):
    def as_sql(self) -> Any: ...  # type: ignore [override]

class SQLUpdateCompiler(BaseSQLUpdateCompiler):
    def as_sql(self) -> Any: ...  # type: ignore [override]
