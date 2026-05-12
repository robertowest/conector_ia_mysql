import mysql.connector
from mysql.connector import Error
from typing import Optional, List, Tuple, Any
from db_config import get_db_config, validate_db_config


class DatabaseConnector:
    def __init__(self, config_path: str = None):
        self.config = get_db_config(config_path)
        validate_db_config(self.config)
        self.connection = None
        self.cursor = None

    def connect(self) -> None:
        try:
            self.connection = mysql.connector.connect(**self.config)
            if self.connection.is_connected():
                self.cursor = self.connection.cursor(dictionary=True)
        except Error as e:
            raise ConnectionError(f"Failed to connect to database: {e}")

    def disconnect(self) -> None:
        if self.cursor:
            self.cursor.close()
        if self.connection and self.connection.is_connected():
            self.connection.close()

    def execute_query(self, query: str, params: Tuple = None) -> None:
        if not self.connection or not self.connection.is_connected():
            raise ConnectionError("Not connected to database")
        
        try:
            self.cursor.execute(query, params or ())
        except Error as e:
            raise RuntimeError(f"Query execution failed: {e}")

    def fetch_one(self) -> Optional[dict]:
        if not self.cursor:
            raise RuntimeError("No query executed")
        return self.cursor.fetchone()

    def fetch_all(self) -> List[dict]:
        if not self.cursor:
            raise RuntimeError("No query executed")
        return self.cursor.fetchall()

    def __enter__(self):
        self.connect()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self.disconnect()
        return False

    def get_table_schema(self, table_name: str) -> List[dict]:
        query = """
            SELECT 
                COLUMN_NAME,
                DATA_TYPE,
                IS_NULLABLE,
                COLUMN_KEY,
                COLUMN_DEFAULT,
                EXTRA,
                CHARACTER_MAXIMUM_LENGTH,
                NUMERIC_PRECISION,
                NUMERIC_SCALE
            FROM INFORMATION_SCHEMA.COLUMNS 
            WHERE TABLE_SCHEMA = %s AND TABLE_NAME = %s
            ORDER BY ORDINAL_POSITION
        """
        self.execute_query(query, (self.config["database"], table_name))
        return self.fetch_all()

    def get_table_foreign_keys(self, table_name: str) -> List[dict]:
        query = """
            SELECT 
                kcu.COLUMN_NAME,
                kcu.CONSTRAINT_NAME,
                kcu.TABLE_NAME,
                kcu.REFERENCED_TABLE_NAME,
                kcu.REFERENCED_COLUMN_NAME
            FROM INFORMATION_SCHEMA.KEY_COLUMN_USAGE kcu
            JOIN INFORMATION_SCHEMA.TABLE_CONSTRAINTS tc
                ON kcu.CONSTRAINT_NAME = tc.CONSTRAINT_NAME
            WHERE kcu.TABLE_SCHEMA = %s 
                AND kcu.TABLE_NAME = %s
                AND tc.CONSTRAINT_TYPE = 'FOREIGN KEY'
        """
        self.execute_query(query, (self.config["database"], table_name))
        return self.fetch_all()

    def get_all_tables(self) -> List[dict]:
        query = """
            SELECT TABLE_NAME 
            FROM INFORMATION_SCHEMA.TABLES 
            WHERE TABLE_SCHEMA = %s AND TABLE_TYPE = 'BASE TABLE'
            ORDER BY TABLE_NAME
        """
        self.execute_query(query, (self.config["database"],))
        return [row["TABLE_NAME"] for row in self.fetch_all()]

    def get_database_schema(self) -> dict:
        schema = {}
        for table_name in self.get_all_tables():
            schema[table_name] = {
                "columns": self.get_table_schema(table_name),
                "foreign_keys": self.get_table_foreign_keys(table_name)
            }
        return schema
