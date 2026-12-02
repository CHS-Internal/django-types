from typing import Any, ClassVar

from django.db import models
from typing_extensions import Self

class Redirect(models.Model):
    id: int
    objects: ClassVar[models.Manager[Self]]
    site: models.ForeignKey[Any] = ...
    site_id: int
    old_path: models.CharField[Any] = ...
    new_path: models.CharField[Any] = ...
