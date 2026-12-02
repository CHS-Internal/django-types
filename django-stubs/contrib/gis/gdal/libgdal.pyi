import sys
from typing import Any

logger: Any
lib_path: Any
lib_names: Any
lib_name: str
lgdal: Any
if sys.platform == "win32":
    lwingdal: Any

def std_call(func: Any) -> Any: ...
def gdal_version() -> Any: ...
def gdal_full_version() -> Any: ...
def gdal_version_info() -> Any: ...

GDAL_VERSION: Any
CPLErrorHandler: Any
# The Python callback, wrapped in a CPLErrorHandler instance.
err_handler: Any

def function(name: Any, args: Any, restype: Any) -> Any: ...

set_error_handler: Any
