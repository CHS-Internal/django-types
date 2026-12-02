from typing import Any

from django.core.handlers.wsgi import WSGIHandler
from django.core.management.commands.runserver import Command as RunserverCommand

class Command(RunserverCommand):
    def get_handler(self, *args: Any, **options: Any) -> WSGIHandler: ...
