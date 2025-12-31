class Customer:
    def __init__(self, id, username, created_at=None):
        self.id = id
        self.username = username
        self.created_at = created_at

    @staticmethod
    def from_row(row):
        return Customer(row['id'], row['username'], row['created_at'])
