from collections.abc import Iterable
from typing import Any

from django.core.serializers import base
from django.core.serializers.base import DeserializedObject
from django.db.models.base import Model
from typing_extensions import override

class Serializer(base.Serializer):
    objects: list[Any]
    def get_dump_object(self, obj: Model) -> dict[str, Any]: ...

# A class since Django 5.0 (was a generator function).
class Deserializer(base.Deserializer):
    def __init__(
        self,
        object_list: Iterable[dict[str, Any]],
        *,
        using: str = ...,
        ignorenonexistent: bool = False,
        **options: Any,
    ) -> None: ...
    @override
    def __iter__(self) -> Deserializer: ...
    @override
    def __next__(self) -> DeserializedObject: ...
