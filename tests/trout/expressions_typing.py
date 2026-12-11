from django.core.cache import DEFAULT_CACHE_ALIAS, caches
from django.core.cache.backends.db import DatabaseCache
from django.db import models, router
from django.db.models import F, Func
from django.db.models.lookups import Exact, GreaterThan


def exactly_one_constraint(fields: list[str]) -> models.CheckConstraint:
    # A lookup is an Expression: it is a constraint's condition, as Django documents.
    return models.CheckConstraint(
        condition=Exact(Func(*[F(f) for f in fields], function="num_nonnulls", output_field=models.IntegerField()), 1),
        name="exactly_one",
    )


def lookup_in_filter() -> models.Q:
    return models.Q(GreaterThan(Func(F("amount"), function="ABS", output_field=models.IntegerField()), 0))


def cache_table() -> tuple[str, str]:
    backend = caches[DEFAULT_CACHE_ALIAS]
    assert isinstance(backend, DatabaseCache)
    # Django routes the cache's model-like CacheEntry class like a model.
    return router.db_for_read(backend.cache_model_class), backend._table
