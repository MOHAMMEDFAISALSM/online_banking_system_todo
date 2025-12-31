class Transaction:
    def __init__(self, id, account_id, transaction_type, amount, timestamp, related_account_id=None):
        self.id = id
        self.account_id = account_id
        self.transaction_type = transaction_type
        self.amount = amount
        self.timestamp = timestamp
        self.related_account_id = related_account_id

    @staticmethod
    def from_row(row):
        return Transaction(
            row['id'], 
            row['account_id'], 
            row['transaction_type'], 
            row['amount'], 
            row['timestamp'],
            row['related_account_id']
        )
