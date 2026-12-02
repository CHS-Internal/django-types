from collections.abc import Iterable

from django.core.mail.backends.base import BaseEmailBackend
from django.core.mail.message import EmailMessage

class EmailBackend(BaseEmailBackend):
    def send_messages(self, messages: Iterable[EmailMessage]) -> int: ...
