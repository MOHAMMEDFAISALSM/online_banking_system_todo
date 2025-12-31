from database.db_manager import DatabaseManager
from models.account import Account
from models.transaction import Transaction
from app.app_config import DB_PATH

class TransactionService:
    def __init__(self):
        self.db = DatabaseManager(DB_PATH)

    def get_user_account(self, user_id):
        row = self.db.fetchone("SELECT * FROM accounts WHERE user_id = ?", (user_id,))
        if row:
            return Account.from_row(row)
        return None

    def get_transactions(self, account_id):
        rows = self.db.fetchall("SELECT * FROM transactions WHERE account_id = ? ORDER BY timestamp DESC", (account_id,))
        return [Transaction.from_row(r) for r in rows]

    def get_account_stats(self, account_id):
        """Fetch total income and expense efficiently using SQL."""
        try:
            query = """
                SELECT 
                    SUM(CASE WHEN transaction_type IN ('DEPOSIT', 'TRANSFER_IN') THEN amount ELSE 0 END) as income,
                    SUM(CASE WHEN transaction_type IN ('WITHDRAW', 'TRANSFER_OUT') THEN amount ELSE 0 END) as expense
                FROM transactions 
                WHERE account_id = ?
            """
            row = self.db.fetchone(query, (account_id,))
            return {
                "income": row["income"] if row["income"] else 0.0,
                "expense": row["expense"] if row["expense"] else 0.0
            }
        except Exception:
            return {"income": 0.0, "expense": 0.0}

    def deposit(self, user_id, amount):
        if amount <= 0: return False, "Invalid amount"
        account = self.get_user_account(user_id)
        if not account: return False, "Account not found"

        new_balance = account.balance + amount
        try:
            self.db.execute("UPDATE accounts SET balance = ? WHERE id = ?", (new_balance, account.id))
            self.db.execute("INSERT INTO transactions (account_id, transaction_type, amount) VALUES (?, 'DEPOSIT', ?)", (account.id, amount))
            return True, "Deposit successful"
        except Exception as e:
            return False, str(e)

    def withdraw(self, user_id, amount):
        if amount <= 0: return False, "Invalid amount"
        account = self.get_user_account(user_id)
        if not account: return False, "Account not found"
        if account.balance < amount: return False, "Insufficient funds"

        new_balance = account.balance - amount
        try:
            self.db.execute("UPDATE accounts SET balance = ? WHERE id = ?", (new_balance, account.id))
            self.db.execute("INSERT INTO transactions (account_id, transaction_type, amount) VALUES (?, 'WITHDRAW', ?)", (account.id, amount))
            return True, "Withdrawal successful"
        except Exception as e:
            return False, str(e)

    def transfer(self, user_id, target_acc_num, amount):
        if amount <= 0: return False, "Invalid amount"
        source_acc = self.get_user_account(user_id)
        if not source_acc: return False, "Source account not found"
        if source_acc.balance < amount: return False, "Insufficient funds"
        
        target_row = self.db.fetchone("SELECT * FROM accounts WHERE account_number = ?", (target_acc_num,))
        if not target_row: return False, "Target account not found"
        target_acc = Account.from_row(target_row)

        if source_acc.id == target_acc.id: return False, "Cannot transfer to self"

        # Begin atomic transaction (conceptual, simplistic here)
        try:
            # Deduct
            self.db.execute("UPDATE accounts SET balance = balance - ? WHERE id = ?", (amount, source_acc.id))
            # Add
            self.db.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, target_acc.id))
            
            # Record
            self.db.execute("INSERT INTO transactions (account_id, transaction_type, amount, related_account_id) VALUES (?, 'TRANSFER_OUT', ?, ?)", (source_acc.id, amount, target_acc.id))
            self.db.execute("INSERT INTO transactions (account_id, transaction_type, amount, related_account_id) VALUES (?, 'TRANSFER_IN', ?, ?)", (target_acc.id, amount, source_acc.id))
            
            return True, "Transfer successful"
        except Exception as e:
            return False, f"Transfer failed: {str(e)}"
