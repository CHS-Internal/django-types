import logging
from collections.abc import Callable
from logging import LogRecord
from typing import Any

from django.core.management.color import Style
from django.utils.functional import _StrOrPromise

request_logger: Any
DEFAULT_LOGGING: Any

def configure_logging(logging_config: str, logging_settings: dict[str, Any]) -> None: ...

class AdminEmailHandler(logging.Handler):
    include_html: bool = ...
    email_backend: str | None = ...
    using: str | None
    reporter_class: type[Any]
    def __init__(
        self,
        include_html: bool = False,
        email_backend: str | None = None,
        reporter_class: str | None = None,
        using: str | None = None,
    ) -> None: ...
    def send_mail(self, subject: _StrOrPromise, message: _StrOrPromise, *args: Any, **kwargs: Any) -> None: ...
    def format_subject(self, subject: str) -> str: ...

class CallbackFilter(logging.Filter):
    callback: Callable[..., Any] = ...
    def __init__(self, callback: Callable[..., Any]) -> None: ...
    def filter(self, record: str | LogRecord) -> bool: ...

class RequireDebugFalse(logging.Filter):
    def filter(self, record: str | LogRecord) -> bool: ...

class RequireDebugTrue(logging.Filter):
    def filter(self, record: str | LogRecord) -> bool: ...

class ServerFormatter(logging.Formatter):
    datefmt: None  # pyright: ignore[reportIncompatibleVariableOverride]
    style: Style = ...
    def __init__(self, *args: Any, **kwargs: Any) -> None: ...
    def uses_server_time(self) -> bool: ...

def log_message(
    logger: logging.Logger,
    message: str,
    *args: Any,
    level: str | None = None,
    status_code: int | None = None,
    request: Any | None = None,
    exception: BaseException | None = None,
    **extra: Any,
) -> None: ...
def log_response(
    message: str,
    *args: Any,
    response: Any | None = None,
    request: Any | None = None,
    logger: logging.Logger = ...,
    level: str | None = None,
    exception: BaseException | None = None,
) -> None: ...
