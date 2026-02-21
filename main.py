from bank import Bank
from account import Account
from storage import Storage

storage = Storage("bank_data.json")
bank = storage.load()

acc1 = Account("1001", "Savings", 300, [])
bank.add_account(acc1)

bank.deposit("1001", 200)

storage.save(bank)

print(bank.get_account("1001").get_balance())