class Account:

    def __init__(self, account_number, account_type, balance, transactions):
        self.account_number = account_number
        self.account_type = account_type
        self.balance = balance
        self.transactions = transactions

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            self.add_transaction(f"Deposit £{amount}")

    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            self.add_transaction(f"Withdraw £{amount}")

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def get_balance(self):
        return self.balance

    def get_transactions(self):
        return self.transactions

    def to_dict(self):
        return {
            "account_number": self.account_number,
            "account_type": self.account_type,
            "balance": self.balance,
            "transactions": self.transactions
        }

  
    def from_dict(cls, data):
        return cls(
            data["account_number"],
            data["account_type"],
            data["balance"],
            data["transactions"]
        )
