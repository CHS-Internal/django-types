from typing import Any, ClassVar

from django import forms
from django.forms.widgets import MultiWidget
from django.utils.functional import _StrOrPromise

__all__ = [
    "BaseRangeField",
    "DateRangeField",
    "DateTimeRangeField",
    "DecimalRangeField",
    "HiddenRangeWidget",
    "IntegerRangeField",
    "RangeWidget",
]

class RangeWidget(MultiWidget):
    def __init__(self, base_widget: forms.Widget | type[forms.Widget], attrs: dict[str, Any] | None = None) -> None: ...
    def decompress(self, value: Any) -> tuple[Any | None, Any | None]: ...

class HiddenRangeWidget(RangeWidget):
    def __init__(self, attrs: dict[str, Any] | None = None) -> None: ...

# range_type is a psycopg Range class (django.db.backends.postgresql.psycopg_any).
class BaseRangeField(forms.MultiValueField):
    default_error_messages: ClassVar[dict[str, _StrOrPromise]]
    base_field: type[forms.Field]
    range_type: type[Any]
    hidden_widget: type[forms.Widget]
    def __init__(self, **kwargs: Any) -> None: ...
    def prepare_value(self, value: Any) -> Any: ...
    def compress(self, values: tuple[Any | None, Any | None]) -> Any | None: ...  # ty: ignore[lost-keyword-for-regular-parameter]

class IntegerRangeField(BaseRangeField): ...
class DecimalRangeField(BaseRangeField): ...
class DateTimeRangeField(BaseRangeField): ...
class DateRangeField(BaseRangeField): ...
