import threading
from typing import Any, TextIO

from django.core.mail.backends.base import BaseEmailBackend
from django.core.mail.message import EmailMessage

class EmailBackend(BaseEmailBackend):
    stream: TextIO
    _lock: threading.RLock
    def __init__(self, fail_silently: bool = False, **kwargs: Any) -> None: ...
    def write_message(self, message: EmailMessage) -> None: ...
