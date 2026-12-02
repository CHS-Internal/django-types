from re import Pattern
from typing import Any

PYPY: bool
PY310: bool
PY311: bool
PY312: bool
PY313: bool
PY314: bool
PY315: bool

def get_version(version: tuple[int, int, int, str, int] | None = None) -> str: ...
def get_main_version(version: tuple[int, int, int, str, int] | None = None) -> str: ...
def get_complete_version(version: tuple[int, int, int, str, int] | None = None) -> tuple[int, int, int, str, int]: ...
def get_docs_version(version: tuple[int, int, int, str, int] | None = None) -> str: ...
def get_git_changeset() -> Any: ...

version_component_re: Pattern[str]

def get_version_tuple(version: str) -> tuple[int, ...]: ...
