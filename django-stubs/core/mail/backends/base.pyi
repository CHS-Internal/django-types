from collections.abc import Iterable
from types import TracebackType
from typing import Any

from django.core.mail.message import EmailMessage
from typing_extensions import Self

class BaseEmailBackend:
    alias: str | None
    # RemovedInDjango2028Warning: reading it warns unless a subclass sets its own.
    fail_silently: bool
    def __init__(
        self,
        fail_silently: bool = ...,
        *,
        alias: str | None = None,
        _ignore_unknown_kwargs: Iterable[str] | None = None,
        **kwargs: Any,
    ) -> None: ...
    def open(self) -> bool | None: ...
    def close(self) -> None: ...
    def __enter__(self) -> Self: ...
    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None: ...
    def send_messages(self, email_messages: Iterable[EmailMessage]) -> int: ...
