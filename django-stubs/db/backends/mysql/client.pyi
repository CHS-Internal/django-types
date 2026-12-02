from django.db.backends.base.client import BaseDatabaseClient

class DatabaseClient(BaseDatabaseClient):
    def runshell(self, parameters: list[str]) -> None: ...
