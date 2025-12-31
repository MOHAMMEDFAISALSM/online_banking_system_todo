import unittest
import sqlite3
import os
import sys

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.auth_service import AuthService
from core.transaction_service import TransactionService
from database.db_manager import DatabaseManager

class TestBankingSystem(unittest.TestCase):
    def setUp(self):
        # Use an in-memory DB for testing or a test file
        self.test_db = "test_bank.db"
        self.db = DatabaseManager(self.test_db)
        
        # Initialize Schema
        with open("database/schema.sql", "r") as f:
            self.db.connection = sqlite3.connect(self.test_db)
            self.db.connection.row_factory = sqlite3.Row
            self.db.connection.executescript(f.read())
        
        # Patch services to use test DB (Quick n Dirty dependency injection)
        self.auth = AuthService()
        self.auth.db = self.db # Override with test DB
        
        self.trans = TransactionService()
        self.trans.db = self.db # Override with test DB

    def tearDown(self):
        self.db.close()
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_registration_and_login(self):
        # 1. Register
        success, msg = self.auth.register("test_user", "pass123")
        self.assertTrue(success)
        
        # 2. Login
        user = self.auth.login("test_user", "pass123")
        self.assertIsNotNone(user)
        self.assertEqual(user.username, "test_user")

    def test_deposit_and_withdraw(self):
        # Setup User
        self.auth.register("money_user", "pass123")
        user = self.auth.login("money_user", "pass123")
        
        # 1. Deposit
        success, msg = self.trans.deposit(user.id, 1000)
        self.assertTrue(success)
        
        account = self.trans.get_user_account(user.id)
        self.assertEqual(account.balance, 1000.0)
        
        # 2. Withdraw
        success, msg = self.trans.withdraw(user.id, 500)
        self.assertTrue(success)
        
        account = self.trans.get_user_account(user.id)
        self.assertEqual(account.balance, 500.0)

    def test_insufficient_funds(self):
        self.auth.register("poor_user", "pass123")
        user = self.auth.login("poor_user", "pass123")
        
        success, msg = self.trans.withdraw(user.id, 100)
        self.assertFalse(success)
        self.assertEqual(msg, "Insufficient funds")

if __name__ == '__main__':
    unittest.main()
