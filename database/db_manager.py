import sqlite3
import os

class DatabaseManager:
    def __init__(self, db_path="database/bank.db"):
        self.db_path = db_path
        self.connection = None

    def connect(self):
        if not self.connection:
            os.makedirs(os.path.dirname(self.db_path), exist_ok=True)
            self.connection = sqlite3.connect(self.db_path)
            self.connection.row_factory = sqlite3.Row  # Return dict-like rows

    def initialize_db(self, schema_path="database/schema.sql"):
        self.connect()
        with open(schema_path, 'r') as f:
            schema = f.read()
        self.connection.executescript(schema)
        self.connection.commit()

    def execute(self, query, params=()):
        self.connect()
        cursor = self.connection.cursor()
        cursor.execute(query, params)
        self.connection.commit()
        return cursor

    def fetchone(self, query, params=()):
        cursor = self.execute(query, params)
        return cursor.fetchone()

    def fetchall(self, query, params=()):
        cursor = self.execute(query, params)
        return cursor.fetchall()

    def close(self):
        if self.connection:
            self.connection.close()
            self.connection = None
