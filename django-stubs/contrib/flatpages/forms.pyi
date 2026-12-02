from typing import Any, ClassVar

import django.forms as forms
from django.contrib.flatpages.models import FlatPage

class FlatpageForm(forms.ModelForm):
    url: Any = ...

    class Meta:
        model: ClassVar[type[FlatPage]]
        fields: ClassVar[str]

    def clean_url(self) -> str: ...
