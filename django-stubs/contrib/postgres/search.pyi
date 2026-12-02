import re
from typing import Any, ClassVar, TypeAlias

from django.db.models import Field
from django.db.models.expressions import Combinable, CombinedExpression, Expression, Func, Value, _OutputField
from django.db.models.fields import FloatField
from django.db.models.lookups import Lookup
from typing_extensions import Self

from .utils import CheckPostgresInstalledMixin

_Expression: TypeAlias = str | Combinable | SearchQueryCombinable

def quote_lexeme(value: str) -> str: ...

spec_chars_re: re.Pattern[str]
multiple_spaces_re: re.Pattern[str]

def normalize_spaces(val: str) -> str | None: ...
def psql_escape(query: str) -> str | None: ...

class SearchVectorExact(Lookup[Any]):
    def process_rhs(self, qn: Any, connection: Any) -> Any: ...
    def as_sql(self, qn: Any, connection: Any) -> Any: ...

class SearchVectorField(CheckPostgresInstalledMixin, Field[Any, Any]): ...
class SearchQueryField(CheckPostgresInstalledMixin, Field[Any, Any]): ...

class SearchConfig(Expression):
    config: Any
    def __init__(self, config: _Expression) -> None: ...
    @classmethod
    def from_parameter(cls, config: _Expression | None) -> SearchConfig | None: ...
    def as_sql(self, compiler: Any, connection: Any) -> Any: ...  # type: ignore[override]

class SearchVectorCombinable:
    ADD: str = ...

class SearchVector(SearchVectorCombinable, Func):
    config: Any | None = ...
    weight: Any | None
    def __init__(
        self, *expressions: _Expression, config: _Expression | None = None, weight: Any | None = None
    ) -> None: ...
    def as_sql(  # type: ignore[override]
        self, compiler: Any, connection: Any, function: str | None = None, template: str | None = None
    ) -> Any: ...

class CombinedSearchVector(SearchVectorCombinable, CombinedExpression):
    config: Any
    def __init__(
        self,
        lhs: Any,
        connector: Any,
        rhs: Any,
        config: _Expression | None,
        output_field: _OutputField | None = None,
    ) -> None: ...

class SearchQueryCombinable:
    BITAND: str = ...
    BITOR: str = ...
    def __or__(self, other: SearchQueryCombinable) -> Self: ...
    def __ror__(self, other: SearchQueryCombinable) -> Self: ...
    def __and__(self, other: SearchQueryCombinable) -> Self: ...
    def __rand__(self, other: SearchQueryCombinable) -> Self: ...

class SearchQuery(SearchQueryCombinable, Func):  # type: ignore[misc]
    SEARCH_TYPES: dict[str, str] = ...
    config: Any
    invert: bool
    def __init__(
        self,
        value: _Expression,
        output_field: _OutputField | None = None,
        *,
        config: _Expression | None = None,
        invert: bool = False,
        search_type: str = "plain",
    ) -> None: ...
    def as_sql(  # type: ignore[override]
        self, compiler: Any, connection: Any, function: str | None = None, template: str | None = None
    ) -> Any: ...
    def __invert__(self) -> Self: ...

class CombinedSearchQuery(SearchQueryCombinable, CombinedExpression):  # type: ignore[misc]
    config: Any
    def __init__(
        self,
        lhs: Any,
        connector: Any,
        rhs: Any,
        config: _Expression | None,
        output_field: _OutputField | None = None,
    ) -> None: ...

class SearchRank(Func):
    output_field: ClassVar[FloatField[Any]]
    def __init__(
        self,
        vector: SearchVector | _Expression,
        query: SearchQuery | _Expression,
        weights: Any | None = None,
        normalization: Any | None = None,
        cover_density: bool = False,
    ) -> None: ...

class SearchHeadline(Func):
    options: dict[str, Any]
    def __init__(
        self,
        expression: _Expression,
        query: SearchQuery | _Expression,
        *,
        config: _Expression | None = None,
        start_sel: str | None = None,
        stop_sel: str | None = None,
        max_words: int | None = None,
        min_words: int | None = None,
        short_word: int | None = None,
        highlight_all: bool | None = None,
        max_fragments: int | None = None,
        fragment_delimiter: str | None = None,
    ) -> None: ...
    def as_sql(  # type: ignore[override]
        self, compiler: Any, connection: Any, function: str | None = None, template: str | None = None
    ) -> Any: ...

class TrigramBase(Func):
    def __init__(self, expression: _Expression, string: str | Combinable, **extra: Any) -> None: ...

class TrigramWordBase(Func):
    def __init__(self, string: str | Combinable, expression: _Expression, **extra: Any) -> None: ...

class TrigramSimilarity(TrigramBase): ...
class TrigramDistance(TrigramBase): ...
class TrigramWordDistance(TrigramWordBase): ...
class TrigramStrictWordDistance(TrigramWordBase): ...
class TrigramWordSimilarity(TrigramWordBase): ...
class TrigramStrictWordSimilarity(TrigramWordBase): ...

class LexemeCombinable:
    BITAND: str = ...
    BITOR: str = ...
    def __or__(self, other: LexemeCombinable) -> CombinedLexeme: ...
    def __ror__(self, other: LexemeCombinable) -> CombinedLexeme: ...
    def __and__(self, other: LexemeCombinable) -> CombinedLexeme: ...
    def __rand__(self, other: LexemeCombinable) -> CombinedLexeme: ...

class Lexeme(LexemeCombinable, Value):  # type: ignore[misc]
    prefix: bool
    invert: bool
    weight: str | None
    def __init__(
        self,
        value: str,
        output_field: _OutputField | None = None,
        *,
        invert: bool = False,
        prefix: bool = False,
        weight: str | None = None,
    ) -> None: ...
    def as_sql(self, compiler: Any, connection: Any) -> Any: ...  # type: ignore[override]
    def __invert__(self) -> Self: ...

class CombinedLexeme(LexemeCombinable, CombinedExpression):  # type: ignore[misc]
    def as_sql(self, compiler: Any, connection: Any) -> Any: ...  # type: ignore[override]
    def __invert__(self) -> Self: ...
