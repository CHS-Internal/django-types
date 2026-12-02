from typing import Any

from django.core.management.commands.inspectdb import Command as InspectDBCommand

class Command(InspectDBCommand):
    def get_field_type(self, connection: Any, table_name: Any, row: Any) -> tuple[str, dict[str, str], list[str]]: ...
