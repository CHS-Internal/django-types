from typing import Any, ClassVar

from django import forms
from django.utils.functional import _StrOrPromise

__all__ = ["HStoreField"]

class HStoreField(forms.CharField):
    default_error_messages: ClassVar[dict[str, _StrOrPromise]]
    def prepare_value(self, value: Any) -> Any: ...
    def to_python(self, value: Any) -> dict[str, str | None]: ...  # type: ignore[override]
    def has_changed(self, initial: Any, data: Any) -> bool: ...
