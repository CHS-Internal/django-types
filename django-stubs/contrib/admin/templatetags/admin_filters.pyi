from typing import Any

from django.template import Library
from django.utils.safestring import SafeString

register: Library

def to_object_display_value(value: Any) -> str: ...
def truncated_unordered_list(value: Any, max_items: int, autoescape: bool = True) -> SafeString: ...
