import sys
import os

# Ensure project root is in python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PyQt6.QtWidgets import QApplication
from ui.main_window import MainWindow
from database.db_manager import DatabaseManager
from app.app_config import DB_PATH, SCHEMA_PATH

def main():
    # Initialize Database
    db = DatabaseManager(DB_PATH)
    # Check if tables exist or just run init (it's safe with IF NOT EXISTS)
    # But initialize_db uses executescript which might error if partially done?
    # No, usually safe. Let's run it once.
    try:
        if not os.path.exists(DB_PATH):
             db.initialize_db(SCHEMA_PATH)
        else:
             # Just to be sure valid schema
             db.initialize_db(SCHEMA_PATH)
    except Exception as e:
        print(f"Database Initialization Warning: {e}")

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
