from typing import Any

from django.contrib.admin import ModelAdmin as ModelAdmin
from django.contrib.gis.forms.widgets import OSMWidget
from django.db.models.fields import Field
from django.forms.fields import Field as FormField
from django.http.request import HttpRequest

class GeoModelAdminMixin:
    gis_widget: type[OSMWidget]
    gis_widget_kwargs: dict[Any, Any]
    def formfield_for_dbfield(
        self, db_field: Field[Any, Any], request: HttpRequest, **kwargs: Any
    ) -> FormField | None: ...

class GISModelAdmin(GeoModelAdminMixin, ModelAdmin[Any]): ...
