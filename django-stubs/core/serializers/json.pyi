import json
from typing import Any, TypeAlias

from _typeshed import SupportsRead
from django.core.serializers.python import Deserializer as PythonDeserializer
from django.core.serializers.python import Serializer as PythonSerializer

_DeserializerInput: TypeAlias = SupportsRead[bytes | str] | bytes | str

class Serializer(PythonSerializer):
    json_kwargs: dict[str, Any]

class Deserializer(PythonDeserializer):
    def __init__(self, stream_or_string: _DeserializerInput, **options: Any) -> None: ...

class DjangoJSONEncoder(json.JSONEncoder):
    allow_nan: bool
    check_circular: bool
    ensure_ascii: bool
    indent: int  # pyright: ignore[reportIncompatibleVariableOverride]
    skipkeys: bool
    sort_keys: bool
