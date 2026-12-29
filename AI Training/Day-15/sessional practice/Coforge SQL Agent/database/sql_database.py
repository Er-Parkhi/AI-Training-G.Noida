import json
import sqlite3
from pathlib import Path
from typing import Any


class SQLDatabase:
    def __init__(self, database_path: str | Path):
        self.database_path = Path(database_path)

    def connect(self, read_only: bool = False) -> sqlite3.Connection:
        if read_only:
            if not self.database_path.is_file():
                raise FileNotFoundError(
                    f"Database file not found: {self.database_path}. "
                    "Run `python demo_database.py` to create the demo database."
                )
            connection = sqlite3.connect(
                f"{self.database_path.resolve().as_uri()}?mode=ro",
                uri=True,
            )
        else:
            self.database_path.parent.mkdir(parents=True, exist_ok=True)
            connection = sqlite3.connect(self.database_path)

        connection.row_factory = sqlite3.Row
        return connection

    def get_schema(self) -> list[dict[str, Any]]:
        connection = self.connect(read_only=True)
        try:
            tables = connection.execute(
                "SELECT name FROM sqlite_master "
                "WHERE type = 'table' AND name NOT LIKE 'sqlite_%' "
                "ORDER BY name"
            ).fetchall()
            schema = []

            for table in tables:
                table_name = table["name"]
                quoted_table_name = table_name.replace('"', '""')
                columns = connection.execute(
                    f'PRAGMA table_info("{quoted_table_name}")'
                ).fetchall()
                schema.append(
                    {
                        "table": table_name,
                        "columns": [
                            {
                                "name": column["name"],
                                "type": column["type"],
                                "nullable": not bool(column["notnull"])
                                and not bool(column["pk"]),
                                "primary_key": bool(column["pk"]),
                            }
                            for column in columns
                        ],
                    }
                )

            return schema
        finally:
            connection.close()

    def execute_read_query(self, query: str, max_rows: int = 100) -> dict[str, Any]:
        statement = query.strip()
        if not statement:
            raise ValueError("SQL query cannot be empty.")

        first_word = statement.split(None, 1)[0].rstrip(";").upper()
        if first_word not in {"SELECT", "WITH"}:
            raise ValueError("Only SELECT queries are allowed.")

        connection = self.connect(read_only=True)
        try:
            connection.set_authorizer(self._authorize_read_only)
            cursor = connection.execute(statement)
            if cursor.description is None:
                raise ValueError("The SQL query must return rows.")

            columns = [column[0] for column in cursor.description]
            rows = cursor.fetchmany(max_rows + 1)
            truncated = len(rows) > max_rows
            result_rows = [
                {column: value for column, value in zip(columns, row)}
                for row in rows[:max_rows]
            ]
            return {
                "columns": columns,
                "rows": result_rows,
                "row_count": len(result_rows),
                "truncated": truncated,
            }
        finally:
            connection.close()

    def execute_read_query_as_json(self, query: str) -> str:
        return json.dumps(self.execute_read_query(query), default=str)

    @staticmethod
    def _authorize_read_only(
        action: int,
        argument_1: str | None,
        argument_2: str | None,
        database_name: str | None,
        source: str | None,
    ) -> int:
        allowed_actions = {
            sqlite3.SQLITE_SELECT,
            sqlite3.SQLITE_READ,
            sqlite3.SQLITE_FUNCTION,
            sqlite3.SQLITE_RECURSIVE,
        }
        if action not in allowed_actions:
            return sqlite3.SQLITE_DENY

        if action == sqlite3.SQLITE_FUNCTION:
            function_name = (argument_2 or "").lower()
            if function_name in {"load_extension", "writefile"}:
                return sqlite3.SQLITE_DENY

        return sqlite3.SQLITE_OK