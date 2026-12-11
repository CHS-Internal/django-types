from typing import Any

from django.db import models
from typing_extensions import assert_type


class CustomCharField(models.CharField):
    pass


class CustomIntegerField(models.IntegerField):
    pass


class RegionCharField(models.CharField):
    # A third-party field that adds its own constructor keyword (django-phonenumber-field does).
    def __init__(self, *args: Any, region: str | None = None, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.region = region


class CustomFieldModel(models.Model):
    nullable_char_default = CustomCharField(max_length=16, null=True, default=None)
    nullable_char_db_default = CustomCharField(max_length=16, null=True, db_default=None)
    nullable_integer_default = CustomIntegerField(null=True, default=None)
    nullable_integer_db_default = CustomIntegerField(null=True, db_default=None)
    region_char = RegionCharField(max_length=16, region="US")
    nullable_region_char = RegionCharField(max_length=16, null=True, region="US")


def check_custom_field_types(instance: CustomFieldModel) -> None:
    assert_type(instance.nullable_char_default, str | None)
    assert_type(instance.nullable_char_db_default, str | None)
    assert_type(instance.nullable_integer_default, int | None)
    assert_type(instance.nullable_integer_db_default, int | None)
    assert_type(instance.nullable_region_char, str | None)
    # mypy types a subclass with its own __init__ from that __init__, not from CharField.__new__.
    assert_type(instance.region_char, str)  # type: ignore[assert-type]


def check_subclass_keyword_passes_through() -> None:
    required = RegionCharField(max_length=16, region="US")
    nullable = RegionCharField(max_length=16, null=True, region="US")
    assert_type(required, models.CharField[str])  # type: ignore[assert-type]
    assert_type(nullable, models.CharField[str | None])  # type: ignore[assert-type]
    # Django's own keywords keep their value types next to the subclass keyword.
    RegionCharField(max_length="x", region="US")  # pyright: ignore[reportArgumentType]  # ty: ignore[invalid-argument-type]
