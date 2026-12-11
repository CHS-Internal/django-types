from typing import Any, ClassVar

from django.core.cache.backends.base import BaseCache
from django.utils.functional import _StrOrPromise

class Options:
    db_table: str
    app_label: str
    model_name: str
    verbose_name: _StrOrPromise
    verbose_name_plural: _StrOrPromise
    object_name: str
    abstract: bool
    managed: bool
    proxy: bool
    swapped: bool
    def __init__(self, table: str) -> None: ...

# The CacheEntry class __init__ builds: not a model, only the _meta a router reads.
class _CacheEntry:
    _meta: ClassVar[Options]

class BaseDatabaseCache(BaseCache):
    cache_model_class: type[_CacheEntry]
    _table: str
    def __init__(self, table: str, params: dict[str, Any]) -> None: ...

class DatabaseCache(BaseDatabaseCache):
    pickle_protocol: ClassVar[int]
