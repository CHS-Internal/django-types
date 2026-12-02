from django.db.backends.base.schema import BaseDatabaseSchemaEditor

# delete_model(model, handle_autom2m=True) is left out: the spatialite stub overrides it as (model, **kwargs).
class DatabaseSchemaEditor(BaseDatabaseSchemaEditor): ...
