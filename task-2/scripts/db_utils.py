"""
Reusable SQLAlchemy Database Utility Module for ApexPlanet Data Analytics (Task 2).

Provides clean helpers for connecting to SQLite (or any SQLAlchemy-supported DB),
executing SQL queries via pandas.read_sql(), loading .sql files, inspecting tables/views,
and writing DataFrames cleanly.
"""

from __future__ import annotations

import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Union

import pandas as pd
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.engine import Engine


DEFAULT_DB_PATH = (
    Path(__file__).resolve().parent.parent / "data" / "superstore_analytics.db"
)


class DatabaseManager:
    """Reusable database utility wrapper around SQLAlchemy and pandas."""

    def __init__(self, db_url: Optional[str] = None, db_path: Optional[Union[str, Path]] = None):
        """Initialize a SQLAlchemy engine for SQLite or a custom DB URL."""
        if db_url:
            self.db_url = db_url
            self.db_path = None
        else:
            resolved_path = Path(db_path) if db_path else DEFAULT_DB_PATH
            resolved_path.parent.mkdir(parents=True, exist_ok=True)
            self.db_path = resolved_path
            self.db_url = f"sqlite:///{resolved_path}"

        self.engine: Engine = create_engine(self.db_url, future=True)

    def test_connection(self) -> bool:
        """Verify database connectivity by executing a lightweight SELECT 1 query."""
        with self.engine.connect() as conn:
            result = conn.execute(text("SELECT 1")).scalar()
        return result == 1

    def query_df(
        self,
        sql: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> pd.DataFrame:
        """Execute a SELECT/WITH SQL query and return results as a pandas DataFrame."""
        with self.engine.connect() as conn:
            return pd.read_sql(text(sql), con=conn, params=params or {})

    def execute_statement(
        self,
        sql: str,
        params: Optional[Dict[str, Any]] = None,
    ) -> None:
        """Execute a DDL/DML SQL statement (CREATE VIEW, INSERT, etc.) inside a transaction."""
        with self.engine.begin() as conn:
            conn.execute(text(sql), params or {})

    def execute_sql_file(self, sql_file: Union[str, Path]) -> List[pd.DataFrame]:
        """
        Execute all SQL statements from a .sql file.
        Returns a list of DataFrames for statements that produce result rows.
        """
        sql_path = Path(sql_file)
        if not sql_path.exists():
            raise FileNotFoundError(f"SQL file not found: {sql_path}")

        raw_sql = sql_path.read_text(encoding="utf-8")
        # Remove single-line comments cleanly before splitting statements
        cleaned_lines = [
            line for line in raw_sql.splitlines() if not line.strip().startswith("--")
        ]
        statements = [
            stmt.strip() for stmt in "\n".join(cleaned_lines).split(";") if stmt.strip()
        ]

        results: List[pd.DataFrame] = []
        with self.engine.begin() as conn:
            for stmt in statements:
                upper_stmt = stmt.lstrip().upper()
                if upper_stmt.startswith(("SELECT", "WITH", "PRAGMA", "EXPLAIN")):
                    df = pd.read_sql(text(stmt), con=conn)
                    results.append(df)
                else:
                    conn.execute(text(stmt))
        return results

    def load_named_queries(self, sql_file: Union[str, Path]) -> Dict[str, str]:
        """
        Parse a .sql file containing `-- QUERY_NAME: <name>` markers into a dict
        mapping query names to executable SQL strings.
        """
        sql_path = Path(sql_file)
        if not sql_path.exists():
            raise FileNotFoundError(f"SQL file not found: {sql_path}")

        queries: Dict[str, str] = {}
        current_name: Optional[str] = None
        buffer: List[str] = []

        for line in sql_path.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if stripped.startswith("-- QUERY_NAME:"):
                if current_name and buffer:
                    queries[current_name] = "\n".join(buffer).strip().rstrip(";")
                current_name = stripped.split(":", 1)[1].strip()
                buffer = []
            elif current_name is not None:
                buffer.append(line)

        if current_name and buffer:
            queries[current_name] = "\n".join(buffer).strip().rstrip(";")

        return queries

    def write_dataframe(
        self,
        df: pd.DataFrame,
        table_name: str,
        if_exists: str = "replace",
    ) -> int:
        """Write a pandas DataFrame into a database table and return row count."""
        df.to_sql(table_name, con=self.engine, if_exists=if_exists, index=False)
        return len(df)

    def list_tables_and_views(self) -> Dict[str, List[str]]:
        """List all tables and views currently present in the database."""
        inspector = inspect(self.engine)
        return {
            "tables": sorted(inspector.get_table_names()),
            "views": sorted(inspector.get_view_names()),
        }

    def get_table_row_counts(self) -> pd.DataFrame:
        """Return row counts for every table and view in the database."""
        objects = self.list_tables_and_views()
        rows = []
        for obj_type, names in [("TABLE", objects["tables"]), ("VIEW", objects["views"])]:
            for name in names:
                count_df = self.query_df(f'SELECT COUNT(*) AS row_count FROM "{name}"')
                rows.append(
                    {
                        "object_type": obj_type,
                        "name": name,
                        "row_count": int(count_df["row_count"].iloc[0]),
                    }
                )
        return pd.DataFrame(rows)


def get_db_manager(db_path: Optional[Union[str, Path]] = None) -> DatabaseManager:
    """Factory helper returning a configured DatabaseManager instance."""
    return DatabaseManager(db_path=db_path)


if __name__ == "__main__":
    db = get_db_manager()
    print(f"Database URL: {db.db_url}")
    print(f"Connection healthy: {db.test_connection()}")
    print(db.get_table_row_counts().to_string(index=False))
