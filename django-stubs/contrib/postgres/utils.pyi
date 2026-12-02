from typing import Any

from django.core.checks import CheckMessage

def prefix_validation_error(error: Any, prefix: Any, code: Any, params: Any) -> Any: ...

class CheckPostgresInstalledMixin:
    def check(self, *args: Any, **kwargs: Any) -> list[CheckMessage]: ...
