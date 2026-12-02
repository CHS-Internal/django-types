from typing import Any

from django.contrib.gis.geos.prototypes.io import WKBWriter as WKBWriter
from django.contrib.gis.geos.prototypes.io import WKTWriter as WKTWriter
from django.contrib.gis.geos.prototypes.io import _WKBReader, _WKTReader

__all__ = ["WKBReader", "WKBWriter", "WKTReader", "WKTWriter"]

# The public readers drop the base's max_geom_collections parameter at runtime.
class WKBReader(_WKBReader):
    def read(self, wkb: Any) -> Any: ...  # type: ignore[override]

class WKTReader(_WKTReader):
    def read(self, wkt: Any) -> Any: ...  # type: ignore[override]
