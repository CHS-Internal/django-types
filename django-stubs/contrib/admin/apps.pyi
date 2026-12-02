from django.apps import AppConfig

class SimpleAdminConfig(AppConfig):
    default_auto_field: str
    default_site: str = ...

class AdminConfig(SimpleAdminConfig):
    default: bool
