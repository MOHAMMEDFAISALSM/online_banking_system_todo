class Account:
    def __init__(self, id, user_id, account_number, balance, created_at=None):
        self.id = id
        self.user_id = user_id
        self.account_number = account_number
        self.balance = balance
        self.created_at = created_at

    @staticmethod
    def from_row(row):
        return Account(row['id'], row['user_id'], row['account_number'], row['balance'], row['created_at'])
