import random
from database.db_manager import DatabaseManager
from utils.security import hash_password, verify_password
from models.customer import Customer
from app.app_config import DB_PATH

class AuthService:
    def __init__(self):
        self.db = DatabaseManager(DB_PATH)

    def login(self, username, password):
        user_row = self.db.fetchone("SELECT * FROM users WHERE username = ?", (username,))
        if user_row and verify_password(user_row['password_hash'], password):
            return Customer.from_row(user_row)
        return None

    def register(self, username, password):
        if self.db.fetchone("SELECT 1 FROM users WHERE username = ?", (username,)):
            return False, "Username already exists"
        
        pwd_hash = hash_password(password)
        try:
            self.db.execute("INSERT INTO users (username, password_hash) VALUES (?, ?)", (username, pwd_hash))
            
            # Create default account
            user_row = self.db.fetchone("SELECT id FROM users WHERE username = ?", (username,))
            acc_num = str(random.randint(1000000000, 9999999999))
            self.db.execute("INSERT INTO accounts (user_id, account_number, balance) VALUES (?, ?, ?)", (user_row['id'], acc_num, 0.0))
            return True, "Registration successful"
        except Exception as e:
            return False, str(e)
