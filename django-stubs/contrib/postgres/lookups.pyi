from typing import Any

from django.db.models import Transform
from django.db.models.lookups import PostgresOperatorLookup

from .search import SearchVectorExact

class DataContains(PostgresOperatorLookup):
    postgres_operator: str

class ContainedBy(PostgresOperatorLookup):
    postgres_operator: str

class Overlap(PostgresOperatorLookup):
    postgres_operator: str

class HasKey(PostgresOperatorLookup):
    postgres_operator: str

class HasKeys(PostgresOperatorLookup):
    postgres_operator: str

class HasAnyKeys(HasKeys): ...
class Unaccent(Transform): ...

class SearchLookup(SearchVectorExact):
    def process_lhs(self, qn: Any, connection: Any) -> Any: ...  # type: ignore[override]

class TrigramSimilar(PostgresOperatorLookup):
    postgres_operator: str

class TrigramWordSimilar(PostgresOperatorLookup):
    postgres_operator: str

class TrigramStrictWordSimilar(PostgresOperatorLookup):
    postgres_operator: str
