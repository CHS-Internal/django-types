import datetime
import uuid
from collections.abc import Callable
from decimal import Decimal
from typing import Any

from django.db.backends.base.base import BaseDatabaseWrapper
from django.db.backends.base.operations import BaseDatabaseOperations
from django.db.models.aggregates import Aggregate
from django.db.models.expressions import Expression
from django.db.models.fields import Field

UNSUPPORTED_DATETIME_AGGREGATES: tuple[type[Aggregate], ...]
DATETIME_FIELDS: tuple[type[Field[Any, Any]], ...]

class DatabaseOperations(BaseDatabaseOperations):
    jsonfield_datatype_values: frozenset[str] = ...
    def convert_datetimefield_value(
        self, value: Any, expression: Expression, connection: BaseDatabaseWrapper
    ) -> datetime.datetime | None: ...
    def convert_datefield_value(
        self, value: Any, expression: Expression, connection: BaseDatabaseWrapper
    ) -> datetime.date | None: ...
    def convert_timefield_value(
        self, value: Any, expression: Expression, connection: BaseDatabaseWrapper
    ) -> datetime.time | None: ...
    def get_decimalfield_converter(
        self, expression: Expression
    ) -> Callable[[Any, Expression, BaseDatabaseWrapper], Decimal | None]: ...
    def convert_uuidfield_value(
        self, value: Any, expression: Expression, connection: BaseDatabaseWrapper
    ) -> uuid.UUID | None: ...
    def convert_booleanfield_value(
        self, value: Any, expression: Expression, connection: BaseDatabaseWrapper
    ) -> bool | None: ...
