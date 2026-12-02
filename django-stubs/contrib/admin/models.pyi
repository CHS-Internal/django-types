from collections.abc import Iterable
from typing import Any, ClassVar, TypeVar

from django.contrib.auth.models import User
from django.contrib.contenttypes.models import ContentType
from django.db import models
from django.utils.functional import _StrOrPromise
from typing_extensions import Self

ADDITION: int
CHANGE: int
DELETION: int
ACTION_FLAG_CHOICES: list[tuple[int, _StrOrPromise]]

_LogEntryT = TypeVar("_LogEntryT", bound=LogEntry)

class LogEntryManager(models.Manager[_LogEntryT]):
    use_in_migrations: bool
    def log_actions(
        self,
        user_id: int,
        queryset: Iterable[models.Model],
        action_flag: int,
        change_message: str | list[Any] = "",
        *,
        single_object: bool = False,
    ) -> _LogEntryT | list[_LogEntryT]: ...

class LogEntry(models.Model):
    id: int
    user_id: int
    content_type_id: int | None
    action_time = models.DateTimeField()
    user = models.ForeignKey[User](User, on_delete=models.CASCADE)
    content_type = models.ForeignKey[ContentType](ContentType, on_delete=models.SET_NULL, null=True, blank=True)
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField()
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField(blank=True)

    objects: ClassVar[LogEntryManager[Self]]

    def get_action_flag_display(self) -> str: ...
    def is_addition(self) -> bool: ...
    def is_change(self) -> bool: ...
    def is_deletion(self) -> bool: ...
    def get_change_message(self) -> str: ...
    def get_edited_object(self) -> models.Model: ...
    def get_admin_url(self) -> str | None: ...
