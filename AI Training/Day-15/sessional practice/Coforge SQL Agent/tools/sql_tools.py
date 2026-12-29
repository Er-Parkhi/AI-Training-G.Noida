import json

from crewai.tools import BaseTool
from pydantic import BaseModel, Field

from database.sql_database import SQLDatabase


class SQLQueryInput(BaseModel):
    query: str = Field(
        ...,
        description="A single read-only SELECT query to run against the SQLite database.",
    )


class DatabaseSchemaInput(BaseModel):
    pass


class DatabaseSchemaTool(BaseTool):
    name: str = "get_database_schema"
    description: str = (
        "Return the names and columns of all tables in the connected SQLite database."
    )
    args_schema: type[BaseModel] = DatabaseSchemaInput
    database: SQLDatabase

    def _run(self) -> str:
        schema = self.database.get_schema()
        return json.dumps(schema)


class ReadOnlySQLQueryTool(BaseTool):
    name: str = "run_read_only_sql_query"
    description: str = (
        "Run one SELECT query against the SQLite database and return at most "
        "100 rows. INSERT, UPDATE, DELETE, DDL, and other statements are blocked."
    )
    args_schema: type[BaseModel] = SQLQueryInput
    database: SQLDatabase

    def _run(self, query: str) -> str:
        return self.database.execute_read_query_as_json(query)