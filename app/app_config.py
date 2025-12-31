import os

# Base directory of the project
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Paths
DB_PATH = os.path.join(BASE_DIR, "database", "bank.db")
SCHEMA_PATH = os.path.join(BASE_DIR, "database", "schema.sql")
THEME_PATH = os.path.join(BASE_DIR, "styles", "theme.qss")

# App Constants
APP_TITLE = "ProBank Desktop"
WINDOW_SIZE = (1000, 700)
