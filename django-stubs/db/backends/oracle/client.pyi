from typing import Any

from django.db.backends.base.client import BaseDatabaseClient as BaseDatabaseClient

class DatabaseClient(BaseDatabaseClient):
    wrapper_name: str = ...
    @staticmethod
    def connect_string(settings_dict: dict[str, Any]) -> str: ...
