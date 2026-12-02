from collections.abc import Callable, Sequence
from types import FunctionType, MethodType
from typing import Any, ClassVar, TypeAlias

from django.http.request import HttpRequest
from django.http.response import HttpResponse
from typing_extensions import TypeVar

_C = TypeVar("_C", bound=Callable[..., Any])

def django_file_prefixes() -> tuple[str, ...]: ...

class RemovedInNextVersionWarning(DeprecationWarning): ...
class RemovedInDjango2028Warning(PendingDeprecationWarning): ...

RemovedAfterNextVersionWarning = RemovedInDjango2028Warning
RemovedInDjango70Warning = RemovedInDjango2028Warning

def warn_about_external_use(
    message: str,
    category: type[Warning] | None,
    *,
    skip_name_prefixes: str | tuple[str, ...] | None = None,
    skip_frames: int = 0,
    internal_modules: tuple[str, ...] | None = None,
) -> None: ...
def warn_about_implementation(
    message: str,
    category: type[Warning] | None,
    target: FunctionType | MethodType | classmethod[Any, Any, Any] | property | staticmethod[Any, Any] | type,
) -> None: ...

class warn_about_renamed_method:
    class_name: str = ...
    old_method_name: str = ...
    new_method_name: str = ...
    deprecation_warning: type[DeprecationWarning] = ...
    def __init__(
        self,
        class_name: str,
        old_method_name: str,
        new_method_name: str,
        deprecation_warning: type[DeprecationWarning],
    ) -> None: ...
    def __call__(self, f: Callable[..., Any]) -> Callable[..., Any]: ...

class RenameMethodsBase(type):
    renamed_methods: Any = ...
    def __new__(cls, name: Any, bases: Any, attrs: Any) -> Any: ...

def deprecate_posargs(deprecation_warning: type[Warning], remappable_names: Sequence[str], /) -> Callable[[_C], _C]: ...

_GetResponseCallable: TypeAlias = Callable[[HttpRequest], HttpResponse]

class MiddlewareMixin:
    sync_capable: ClassVar[bool]
    async_capable: ClassVar[bool]
    get_response: _GetResponseCallable
    async_mode: bool
    def __init__(self, get_response: _GetResponseCallable) -> None: ...
    def __call__(self, request: HttpRequest) -> HttpResponse: ...
    async def __acall__(self, request: HttpRequest) -> HttpResponse: ...
