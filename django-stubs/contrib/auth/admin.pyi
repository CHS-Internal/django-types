from typing import Any, ClassVar, TypeAlias

import django.contrib.admin as admin
from django import forms
from django.contrib.admin.options import _FieldOpts
from django.db.models.fields.related import ManyToManyField
from django.forms.models import ModelMultipleChoiceField
from django.http.request import HttpRequest
from django.http.response import HttpResponse
from django.utils.functional import _StrOrPromise

_UserFieldsets: TypeAlias = tuple[tuple[_StrOrPromise | None, _FieldOpts], ...]

class GroupAdmin(admin.ModelAdmin[Any]):
    def formfield_for_manytomany(
        self, db_field: ManyToManyField[Any, Any], request: HttpRequest | None = None, **kwargs: Any
    ) -> ModelMultipleChoiceField[Any] | None: ...

class UserAdmin(admin.ModelAdmin[Any]):
    change_user_password_template: Any = ...
    fieldsets: ClassVar[_UserFieldsets]  # pyright: ignore[reportIncompatibleVariableOverride]
    add_fieldsets: ClassVar[_UserFieldsets]
    list_filter: ClassVar[tuple[str, ...]]  # pyright: ignore[reportIncompatibleVariableOverride]
    add_form: Any = ...
    change_password_form: Any = ...
    def get_form(  # type: ignore[override]
        self, request: HttpRequest, obj: Any | None = None, **kwargs: Any
    ) -> type[forms.ModelForm[Any]]: ...
    def user_change_password(self, request: HttpRequest, id: str, form_url: str = "") -> HttpResponse: ...
