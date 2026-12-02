from django.contrib import admin
from django.contrib.admin.filters import EmptyFieldListFilter
from django.contrib.admin.options import Action, ActionLocation
from django.db.models import QuerySet
from django.http import HttpRequest

from .models import IndexModel


@admin.register(IndexModel)
class IndexModelAdmin(admin.ModelAdmin[IndexModel]):
    list_display = [
        "pub_date",
        "title",
        "author",
        "height",
        "weight",
    ]
    list_filter = [
        ("author", EmptyFieldListFilter),
        "pub_date",
    ]


class ActionsAdmin(admin.ModelAdmin[IndexModel]):
    @admin.action(description="Archive")
    def archive(self, request: HttpRequest, queryset: QuerySet[IndexModel]) -> None: ...

    def get_actions(
        self, request: HttpRequest, action_location: ActionLocation = ActionLocation.CHANGE_LIST
    ) -> dict[str, Action]:
        # An action returning None (Django's usual) goes into the actions map.
        actions = super().get_actions(request, action_location)
        actions.pop("delete_selected", None)
        actions["archive"] = Action(
            func=ActionsAdmin.archive,
            name="archive",
            description="Archive",
            plural_description="Archive",
            locations=[ActionLocation.CHANGE_LIST],
        )
        return actions
