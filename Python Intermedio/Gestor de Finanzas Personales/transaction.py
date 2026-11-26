class Transaction:

    def __init__(self, date, title, amount, category, transaction_type):
        self.date = date
        self.title = title
        self.amount = amount
        self.category = category
        self.transaction_type = transaction_type
