import email.message
from collections.abc import Sequence
from email._policybase import Policy
from email.message import Message, MIMEPart
from email.mime.base import MIMEBase
from email.mime.message import MIMEMessage
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText
from email.utils import make_msgid as make_msgid
from typing import Any, NamedTuple, TypeAlias

from django.utils.functional import _StrOrPromise

# RemovedInDjango2028Warning: utf8_charset* through MIMEMixin and the SafeMIME* classes.
utf8_charset: Any
utf8_charset_qp: Any
DEFAULT_ATTACHMENT_MIME_TYPE: str
RFC5322_EMAIL_LINE_LENGTH_LIMIT: int

BadHeaderError = ValueError

ADDRESS_HEADERS: set[str]

def forbid_multi_line_headers(name: str, val: str, encoding: str | None) -> tuple[str, str]: ...
def sanitize_address(addr: tuple[str, str] | str, encoding: str) -> str: ...

class MIMEMixin:
    def as_string(self, unixfrom: bool = False, linesep: str = "\n") -> str: ...
    def as_bytes(self, unixfrom: bool = False, linesep: str = "\n") -> bytes: ...

class SafeMIMEMessage(MIMEMixin, MIMEMessage):  # type: ignore[misc]
    defects: list[Any]
    epilogue: None  # pyright: ignore[reportIncompatibleVariableOverride]
    policy: Policy
    preamble: None  # pyright: ignore[reportIncompatibleVariableOverride]

class SafeMIMEText(MIMEMixin, MIMEText):  # type: ignore[misc]
    defects: list[Any]
    epilogue: None  # pyright: ignore[reportIncompatibleVariableOverride]
    policy: Policy
    preamble: None  # pyright: ignore[reportIncompatibleVariableOverride]
    encoding: str | None
    def __init__(self, _text: str, _subtype: str = "plain", _charset: str | None = None) -> None: ...

class SafeMIMEMultipart(MIMEMixin, MIMEMultipart):  # type: ignore[misc]
    defects: list[Any]
    epilogue: None  # pyright: ignore[reportIncompatibleVariableOverride]
    policy: Policy
    preamble: None  # pyright: ignore[reportIncompatibleVariableOverride]
    encoding: str | None
    def __init__(
        self,
        _subtype: str = "mixed",
        boundary: str | None = None,
        _subparts: Sequence[Message] | None = None,
        encoding: str | None = None,
        **_params: Any,
    ) -> None: ...

class EmailAlternative(NamedTuple):
    content: Any
    mimetype: str

class EmailAttachment(NamedTuple):
    filename: str | None
    content: Any
    mimetype: str

_AttachmentContent: TypeAlias = bytes | EmailMessage | Message | str
_AttachmentTuple: TypeAlias = (
    tuple[str, _AttachmentContent] | tuple[str | None, _AttachmentContent, str] | tuple[str, _AttachmentContent, None]
)

class EmailMessage:
    content_subtype: str
    encoding: str | None
    to: list[str]
    cc: list[str]
    bcc: list[str]
    reply_to: list[str]
    from_email: str
    subject: _StrOrPromise
    body: _StrOrPromise
    attachments: list[Any]
    extra_headers: dict[str, Any]
    # RemovedInDjango2028Warning: reading or writing it warns.
    connection: Any
    def __init__(
        self,
        subject: _StrOrPromise = "",
        body: _StrOrPromise | None = "",
        from_email: str | None = None,
        to: Sequence[str] | None = None,
        *,
        bcc: Sequence[str] | None = None,
        connection: Any | None = None,
        attachments: Sequence[MIMEPart | MIMEBase | _AttachmentTuple] | None = None,
        headers: dict[str, str] | None = None,
        cc: Sequence[str] | None = None,
        reply_to: Sequence[str] | None = None,
    ) -> None: ...
    def message(self, *, policy: Policy = ...) -> email.message.EmailMessage: ...
    def recipients(self) -> list[str]: ...
    def send(self, fail_silently: bool = False, *, using: str | None = None) -> int: ...
    def attach(
        self,
        filename: MIMEPart | MIMEBase | str | None = None,
        content: _AttachmentContent | None = None,
        mimetype: str | None = None,
    ) -> None: ...
    def attach_file(self, path: str, mimetype: str | None = None) -> None: ...

class EmailMultiAlternatives(EmailMessage):
    alternatives: list[EmailAlternative]
    def __init__(
        self,
        subject: _StrOrPromise = "",
        body: _StrOrPromise | None = "",
        from_email: str | None = None,
        to: Sequence[str] | None = None,
        *,
        bcc: Sequence[str] | None = None,
        connection: Any | None = None,
        attachments: Sequence[MIMEPart | MIMEBase | _AttachmentTuple] | None = None,
        headers: dict[str, str] | None = None,
        alternatives: Sequence[tuple[_AttachmentContent, str]] | None = None,
        cc: Sequence[str] | None = None,
        reply_to: Sequence[str] | None = None,
    ) -> None: ...
    def attach_alternative(self, content: _AttachmentContent, mimetype: str) -> None: ...
    def body_contains(self, text: str) -> bool: ...
