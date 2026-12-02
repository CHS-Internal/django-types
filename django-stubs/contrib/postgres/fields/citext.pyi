from typing import Any, Literal, overload, type_check_only

from django.db.models.fields import CharField, EmailField, TextField
from typing_extensions import TypeVar

__all__ = ["CICharField", "CIEmailField", "CITextField"]

_C = TypeVar("_C", bound=str | None, default=str | None)

# Removed from runtime in Django 5.1; still referenced by django.db.models.options.
@type_check_only
class CIText: ...

# The three fields below are kept only for historical migrations since Django 5.1.
class CICharField(CharField[_C]):
    system_check_removed_details: dict[str, Any] | None
    @overload
    def __new__(cls, *args: Any, null: Literal[False] = False, **kwargs: Any) -> CICharField[str]: ...
    @overload
    def __new__(cls, *args: Any, null: Literal[True], **kwargs: Any) -> CICharField[str | None]: ...

class CIEmailField(EmailField[_C]):
    system_check_removed_details: dict[str, Any] | None
    @overload
    def __new__(cls, *args: Any, null: Literal[False] = False, **kwargs: Any) -> CIEmailField[str]: ...
    @overload
    def __new__(cls, *args: Any, null: Literal[True], **kwargs: Any) -> CIEmailField[str | None]: ...

class CITextField(TextField[_C]):
    system_check_removed_details: dict[str, Any] | None
    @overload
    def __new__(cls, *args: Any, null: Literal[False] = False, **kwargs: Any) -> CITextField[str]: ...
    @overload
    def __new__(cls, *args: Any, null: Literal[True], **kwargs: Any) -> CITextField[str | None]: ...
