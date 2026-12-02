from typing import Any

from django.db.models import JSONField as BuiltinJSONField

__all__ = ["JSONField"]

# Kept only for historical migrations; use django.db.models.JSONField.
class JSONField(BuiltinJSONField[Any]):
    system_check_removed_details: dict[str, Any] | None
