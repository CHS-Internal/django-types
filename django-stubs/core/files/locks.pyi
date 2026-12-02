import sys
from typing import Any

__all__ = ("LOCK_EX", "LOCK_NB", "LOCK_SH", "lock", "unlock")

LOCK_SH: int
LOCK_NB: int
LOCK_EX: int

if sys.platform == "win32":
    from ctypes import Structure, Union

    ULONG_PTR: Any
    PVOID: Any

    class _OFFSET(Structure): ...
    class _OFFSET_UNION(Union): ...
    class OVERLAPPED(Structure): ...

def lock(f: Any, flags: int) -> bool: ...
def unlock(f: Any) -> bool: ...
