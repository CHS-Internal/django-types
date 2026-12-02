import json
from collections.abc import Callable, Sequence
from typing import Any, TypeVar

from django.contrib.messages.storage.base import BaseStorage

_T = TypeVar("_T")

class MessageEncoder(json.JSONEncoder):
    allow_nan: bool
    check_circular: bool
    ensure_ascii: bool
    skipkeys: bool
    sort_keys: bool
    message_key: str = ...
    def default(self, obj: Any) -> Any: ...

class MessageDecoder(json.JSONDecoder):
    def process_messages(self, obj: Any) -> Any: ...
    def decode(self, s: str, **kwargs: Any) -> Any: ...  # type: ignore[override]

class MessagePartSerializer:
    def dumps(self, obj: Any) -> list[str]: ...

class MessagePartGatherSerializer:
    def dumps(self, obj: Any) -> bytes: ...

class MessageSerializer:
    def loads(self, data: bytes | str) -> Any: ...

class CookieStorage(BaseStorage):
    cookie_name: str = ...
    max_cookie_size: int = ...
    not_finished: str = ...
    not_finished_json: str
    key_salt: str

def bisect_keep_left(a: Sequence[_T], fn: Callable[[Sequence[_T]], bool]) -> int: ...
def bisect_keep_right(a: Sequence[_T], fn: Callable[[Sequence[_T]], bool]) -> int: ...
