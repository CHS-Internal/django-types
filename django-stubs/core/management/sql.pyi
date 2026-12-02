from typing import Any

from django.core.management.color import Style

def sql_flush(
    style: Style,
    connection: Any,
    reset_sequences: bool = True,
    allow_cascade: bool = False,
) -> list[str]: ...
def emit_pre_migrate_signal(verbosity: int, interactive: bool, db: str, **kwargs: Any) -> None: ...
def emit_post_migrate_signal(verbosity: int, interactive: bool, db: str, **kwargs: Any) -> None: ...
