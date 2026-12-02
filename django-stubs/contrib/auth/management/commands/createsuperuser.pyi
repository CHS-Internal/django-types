import getpass as getpass
from typing import Any

from django.core.management.base import BaseCommand
from django.db.models.fields import Field
from django.utils.functional import cached_property

PASSWORD_FIELD: str

class NotRunningInTTYException(Exception): ...

class Command(BaseCommand):
    stdin: Any
    def get_input_data(self, field: Field[Any, Any], message: str, default: Any | None = None) -> Any: ...
    @cached_property
    def username_is_unique(self) -> bool: ...
    @cached_property
    def natural_key_defined(self) -> bool: ...
