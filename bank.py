class Bank:

    def __init__(self):
        self.accounts = {}

    def add_account(self, account):
        self.accounts[account.account_number] = account

    def get_account(self, account_number):
        return self.accounts.get(account_number)

    def remove_account(self, account_number):
        return self.accounts.pop(account_number, None)

    def deposit(self, account_number, amount):
        account = self.accounts.get(account_number)
        if account and amount > 0:
            account.deposit(amount)

    def withdraw(self, account_number, amount):
        account = self.accounts.get(account_number)
        if account and amount > 0:
            account.withdraw(amount)

    def transfer(self, from_account, to_account, amount):
        sender = self.accounts.get(from_account)
        receiver = self.accounts.get(to_account)

        if sender and receiver and amount > 0:
            if sender.get_balance() >= amount:
                sender.withdraw(amount)
                receiver.deposit(amount)

    def get_all_accounts(self):
        return list(self.accounts.values())