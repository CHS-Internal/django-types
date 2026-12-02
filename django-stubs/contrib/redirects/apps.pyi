from typing import Any

from django.apps import AppConfig as AppConfig

class RedirectsConfig(AppConfig):
    default_auto_field: str
    name: str = ...
    verbose_name: Any = ...
