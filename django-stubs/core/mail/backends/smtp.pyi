import smtplib
import ssl
import threading
from typing import Any

from django.core.mail.backends.base import BaseEmailBackend
from django.utils.functional import cached_property

class EmailBackend(BaseEmailBackend):
    host: str
    port: int
    username: str | None
    password: str | None
    use_tls: bool
    use_ssl: bool
    timeout: float | None
    ssl_keyfile: str | None
    ssl_certfile: str | None
    connection: smtplib.SMTP_SSL | smtplib.SMTP | None
    _lock: threading.RLock
    def __init__(
        self,
        host: str | None = None,
        port: int | None = None,
        username: str | None = None,
        password: str | None = None,
        use_tls: bool | None = None,
        fail_silently: bool = False,
        use_ssl: bool | None = None,
        timeout: float | None = None,
        ssl_keyfile: str | None = None,
        ssl_certfile: str | None = None,
        **kwargs: Any,
    ) -> None: ...
    @property
    def connection_class(self) -> type[smtplib.SMTP]: ...
    @cached_property
    def ssl_context(self) -> ssl.SSLContext: ...
    def prep_address(self, address: str, force_ascii: bool = True) -> str: ...
